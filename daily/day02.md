# Day 2 — My first LLM call

**Project:** StudyBuddy  
**Learning domain:** AI agents and agentic AI

## What I learned

- A virtual environment keeps this project's Python packages separate from other projects.
- LangChain gives me a common interface for calling chat models and working with messages.
- Groq receives the messages through an API. The API key belongs in a local `.env` file.
- A system message sets the assistant's role, a human message contains the question, and an AI message contains the reply.
- Temperature controls sampling variation. Lower values generally give steadier replies. Maximum tokens limits the length of the reply.

## StudyBuddy setup

I added `studybuddy/llm.py` with a `get_llm()` function that returns a Groq chat model. The model name, temperature and output limit can be changed when calling it.

The `day02_demo.py` script asks the same question with a patient teacher, a strict examiner and a cricket-loving friend. It also compares the teacher at temperatures 0 and 1.

## Experiment results

Run `python day02_demo.py` after adding a Groq key to `.env`. Record the actual replies and observations here after running it.

- Patient teacher
- Strict examiner
- Cricket friend
- Temperature 0 compared with 1

## References

- [Python virtual environments](https://docs.python.org/3/library/venv.html)
- [Groq quickstart](https://console.groq.com/docs/quickstart)
- [Groq models](https://console.groq.com/docs/models)
- [LangChain chat models](https://docs.langchain.com/oss/python/langchain/models)
- [LangChain messages](https://docs.langchain.com/oss/python/langchain/messages)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
