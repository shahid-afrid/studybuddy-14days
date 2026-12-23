# Day 3 — Comparing models

I asked three questions at temperature 0 through the same LangChain interface. Each call was timed from request to reply. Scores are my judgment for this single run, where 5 means a clear and accurate answer.

1. Explain what an AI agent is in two sentences for a beginner.
2. A study assistant searches my notes but finds no relevant passage. What should it do? Answer in two sentences.
3. A student says Python was created by Microsoft in 1995. Correct the claim in two sentences.

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average time | Quality |
| --- | ---: | ---: | ---: | ---: | ---: |
| Groq GPT OSS 120B | 7.79 s | 0.43 s | 0.37 s | 2.86 s | 4/5 |
| Groq GPT OSS 20B | 0.56 s | 0.39 s | 0.30 s | 0.42 s | 4/5 |
| Local Ollama llama3.2 | 96.70 s | 1.42 s | 8.31 s | 35.48 s | 2/5 |

Both Groq models corrected the Python claim in this run. The local model named Guido van Rossum but invented an earlier name, “Molder,” and said Python was renamed in 1994. For the missing-notes question, both Groq models suggested clarifying the question. The local model suggested trying to recall the missing passage, which would be risky for a source-based study assistant. StudyBuddy should state clearly when its notes cannot support an answer.

I kept **GPT OSS 120B on Groq** as the current StudyBuddy default because it gave a factual answer and was responsive after the first call. The 20B model was also accurate in this run and was faster overall. The 120B first call took much longer, so the average is sensitive to startup latency. This is a first impression, not a benchmark.

## Local model attempt

Ollama and `llama3.2` ran locally for all three prompts. The first call includes model loading time. The model files are stored in `D:\Ollama\models` because C: has little free space. I used a local Ollama server on port 11435 with `OLLAMA_MODELS` pointing to that folder.

## What I learned

Open-weight models such as Llama and GPT OSS can be run on compatible local hardware. Closed models such as Claude and Gemini are accessed through their providers' services. Local use can keep prompts on the laptop, while Groq handles requests in its cloud. The right choice also depends on answer quality, hardware, speed, price, context window and usage limits.

In LangChain, `langchain-core` defines shared model and message interfaces. `langchain` contains higher-level components. Integration packages such as `langchain-groq` and `langchain-ollama` connect providers. LangGraph supports stateful workflows, and LangSmith helps inspect and evaluate runs. StudyBuddy's `get_llm()` now reads `LLM_PROVIDER` from `.env`, so the rest of the app can call either provider in the same way.

## Sources

- [Groq supported models](https://console.groq.com/docs/models)
- [LangChain ChatOllama integration](https://docs.langchain.com/oss/python/integrations/chat/ollama)
- [Python history](https://docs.python.org/3/faq/general.html)
