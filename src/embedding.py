from langchain_ollama import OllamaEmbeddings

from src.config import EMBEDDING_MODEL


def get_embeddings() -> OllamaEmbeddings:
    """Embedding model used for BOTH indexing and querying."""
    return OllamaEmbeddings(model=EMBEDDING_MODEL)