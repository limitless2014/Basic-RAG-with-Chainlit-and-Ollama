from pathlib import Path

LLM_MODEL = "llama3.2:3b"
EMBEDDING_MODEL = "nomic-embed-text"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
TOP_K = 4

CHROMA_DIR = Path("chroma_db")