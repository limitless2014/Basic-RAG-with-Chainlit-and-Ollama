from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough

from src.llm import get_llm
from src.prompt import RAG_PROMPT


def format_docs(docs: list[Document]) -> str:
    return "\n\n".join(doc.page_content for doc in docs)


def build_rag_chain(retriever):
    """question -> retrieve -> prompt -> LLM -> answer (and keep the chunks)."""
    llm = get_llm()

    generate = (
        (lambda x: {"context": format_docs(x["docs"]), "question": x["question"]})
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )

    return RunnableParallel(
        docs=retriever,
        question=RunnablePassthrough(),
    ).assign(answer=generate)