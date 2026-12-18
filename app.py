import uuid
import chainlit as cl
from src.chain import build_rag_chain
from src.embedding import get_embeddings
from src.loader import load_pdf
from src.retriever import get_retriever
from src.splitter import split_documents
from src.vectorstore import build_vectorstore


@cl.on_chat_start
async def on_chat_start():
    files = None
    while files is None:
        files = await cl.AskFileMessage(
            content="Upload one or more PDF files to get started.",
            accept=["application/pdf"],
            max_files=5,
            max_size_mb=50,
            timeout=300,
        ).send()

    status = cl.Message(content="Processing your documents...")
    await status.send()

    # Indexing: load -> split -> embed -> store
    documents = []
    for file in files:
        documents.extend(await cl.make_async(load_pdf)(file.path, file.name))

    chunks = await cl.make_async(split_documents)(documents)
    embeddings = get_embeddings()
    vectorstore = await cl.make_async(build_vectorstore)(
        chunks, embeddings, f"session_{uuid.uuid4().hex[:8]}"
    )

    # Retrieval + generation
    retriever = get_retriever(vectorstore)
    cl.user_session.set("chain", build_rag_chain(retriever))

    status.content = (
        f"Ready! Indexed {len(files)} file(s) into {len(chunks)} chunks. "
        "Ask me anything."
    )
    await status.update()


@cl.on_message
async def on_message(message: cl.Message):
    chain = cl.user_session.get("chain")

    answer_msg = cl.Message(content="")
    docs = []

    async for chunk in chain.astream(message.content):
        if "docs" in chunk:
            docs = chunk["docs"]
        if "answer" in chunk:
            await answer_msg.stream_token(chunk["answer"])

    # Show which chunks the answer came from
    elements, names = [], []
    for i, doc in enumerate(docs, start=1):
        name = f"Source {i}"
        label = f"{doc.metadata.get('source', 'file')} (page {doc.metadata.get('page', 0) + 1})"
        elements.append(
            cl.Text(name=name, content=f"{label}\n\n{doc.page_content}", display="side")
        )
        names.append(name)

    if names:
        answer_msg.content += "\n\n**Sources:** " + ", ".join(names)
    answer_msg.elements = elements
    await answer_msg.send()