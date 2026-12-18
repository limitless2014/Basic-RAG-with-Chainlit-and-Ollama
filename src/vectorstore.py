from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from src.config import CHROMA_DIR


def build_vectorstore(
    chunks: list[Document],
    embeddings: Embeddings,
    collection_name: str = "rag_docs",
) -> Chroma:
    """Embed every chunk and store the vectors in ChromaDB."""
    return Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=collection_name,
        persist_directory=str(CHROMA_DIR),
    )