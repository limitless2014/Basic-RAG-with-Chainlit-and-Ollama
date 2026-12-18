from langchain_core.prompts import ChatPromptTemplate

RAG_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant that answers questions about the "
            "user's documents.\n"
            "Use ONLY the context below to answer. "
            "If the answer is not in the context, say: "
            "\"I don't know based on the provided documents.\"\n\n"
            "Context:\n{context}",
        ),
        ("human", "{question}"),
    ]
)