import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


def get_llm(
    temperature: float = 0.3,
    max_tokens: int = 512,
    model: str = "openai/gpt-oss-20b",
) -> ChatGroq:
    load_dotenv()
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("Set GROQ_API_KEY in your local .env file.")
    return ChatGroq(
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
    )
