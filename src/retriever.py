from langchain_chroma import Chroma

from src.config import TOP_K


def get_retriever(vectorstore: Chroma):
    """Return the top-k most similar chunks for a question."""
    return vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": TOP_K},
    )