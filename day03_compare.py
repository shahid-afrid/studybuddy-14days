import os
import sys
import time

from studybuddy.llm import get_llm

PROMPTS = [
    "Explain what an AI agent is in two sentences for a beginner.",
    "A study assistant searches my notes but finds no relevant passage. What should it do? Answer in two sentences.",
    "A student says Python was created by Microsoft in 1995. Correct the claim in two sentences.",
]
MODELS = [
    ("Groq 120B", "groq", "openai/gpt-oss-120b"),
    ("Groq 20B", "groq", "openai/gpt-oss-20b"),
    ("Ollama 3B", "ollama", "llama3.2"),
]

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for label, provider, model in MODELS:
        os.environ["LLM_PROVIDER"] = provider
        llm = get_llm(temperature=0, max_tokens=512, model=model)
        for number, prompt in enumerate(PROMPTS, 1):
            start = time.perf_counter()
            try:
                answer = llm.invoke(prompt).content
                print(f"{label} | {number} | {time.perf_counter() - start:.2f}s | {answer!r}", flush=True)
            except Exception as exc:
                print(f"{label} | {number} | ERROR | {type(exc).__name__}: {exc}", flush=True)
