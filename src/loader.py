from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


def load_pdf(file_path: str | Path, display_name: str | None = None) -> list[Document]:
    """Load a PDF. Returns one Document per page."""
    documents = PyPDFLoader(str(file_path)).load()

    # Uploaded files live in a temp folder, so show the real file name instead
    if display_name:
        for doc in documents:
            doc.metadata["source"] = display_name

    return documents