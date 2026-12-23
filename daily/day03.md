# Day 3 — Comparing models

I asked three questions at temperature 0 through the same LangChain interface. Each call was timed from request to reply. Scores are my judgment for this single run, where 5 means a clear and accurate answer.

1. Explain what an AI agent is in two sentences for a beginner.
2. A study assistant searches my notes but finds no relevant passage. What should it do? Answer in two sentences.
3. A student says Python was created by Microsoft in 1995. Correct the claim in two sentences.

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average time | Quality |
| --- | ---: | ---: | ---: | ---: | ---: |
| Groq GPT OSS 120B | 0.72 s | 0.41 s | 0.38 s | 0.50 s | 4/5 |
| Groq GPT OSS 20B | 0.41 s | 0.59 s | 0.40 s | 0.47 s | 3/5 |

Both models answered quickly. The 120B model correctly named Guido van Rossum and the early Python release. The 20B model corrected the creator but also said Python had *always* been maintained by the Python Software Foundation. That overstates the Foundation's role in Python's early history. For the missing-notes question, both suggested clarifying the question. StudyBuddy should still state clearly when its own notes cannot support an answer.

I picked **GPT OSS 120B on Groq** as the current StudyBuddy default because it gave the stronger factual answer in this small comparison. The timing difference was negligible in these calls. This is a first impression, not a benchmark.

## Local model attempt

I prepared the Ollama integration and tried the same prompts with `llama3.2`. Ollama was not serving requests at the time, so all three local calls failed with a connection error. The table contains only completed calls. After Ollama is installed and `ollama pull llama3.2` succeeds, the script can be rerun to add local results.

## What I learned

Open-weight models such as Llama and GPT OSS can be run on compatible local hardware. Closed models such as Claude and Gemini are accessed through their providers' services. Local use can keep prompts on the laptop, while Groq handles requests in its cloud. The right choice also depends on answer quality, hardware, speed, price, context window and usage limits.

In LangChain, `langchain-core` defines shared model and message interfaces. `langchain` contains higher-level components. Integration packages such as `langchain-groq` and `langchain-ollama` connect providers. LangGraph supports stateful workflows, and LangSmith helps inspect and evaluate runs. StudyBuddy's `get_llm()` now reads `LLM_PROVIDER` from `.env`, so the rest of the app can call either provider in the same way.

## Sources

- [Groq supported models](https://console.groq.com/docs/models)
- [LangChain ChatOllama integration](https://docs.langchain.com/oss/python/integrations/chat/ollama)
- [Python history](https://docs.python.org/3/faq/general.html)
