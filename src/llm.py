from langchain_ollama import ChatOllama

from src.config import LLM_MODEL


def get_llm() -> ChatOllama:
    return ChatOllama(model=LLM_MODEL, temperature=0)