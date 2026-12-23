import os

from dotenv import load_dotenv
from langchain_core.language_models import BaseChatModel
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama


def get_llm(
    temperature: float = 0.3,
    max_tokens: int = 512,
    model: str | None = None,
) -> BaseChatModel:
    load_dotenv()
    provider = os.getenv("LLM_PROVIDER", "groq").lower()
    if provider == "ollama":
        return ChatOllama(
            model=model or "llama3.2",
            temperature=temperature,
            num_predict=max_tokens,
        )
    if provider == "groq":
        if not os.getenv("GROQ_API_KEY"):
            raise RuntimeError("Set GROQ_API_KEY in your local .env file.")
        return ChatGroq(
            model=model or "openai/gpt-oss-120b",
            temperature=temperature,
            max_tokens=max_tokens,
        )
    raise ValueError(f"Unsupported LLM_PROVIDER: {provider}. Use groq or ollama.")
