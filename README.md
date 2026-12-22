# StudyBuddy

StudyBuddy is a study assistant I’m building during the 14 Days of AI Agents challenge. My starting topic is AI agents and large language models. I want it to explain technical ideas clearly and help me study from my own notes.

## Planned capabilities

- Explain concepts in beginner-friendly language.
- Summarize study materials.
- Answer questions using uploaded notes and show the supporting sources.
- Say when the notes do not contain an answer.
- Create flashcards, quizzes and practice questions.
- Use tools for study tasks and keep useful learning context.

These are goals for the project, not features that are all built yet. I’ll add them as I work through the challenge.

## Learning materials

The [`data/`](data/) folder has short notes and links to public references about agents, tools and agent workflows. The source list is in [`data/SOURCES.md`](data/SOURCES.md).

## Project progress

I’m building StudyBuddy step by step, starting with LLM basics and agent concepts. Python is the implementation language; the learning topic is AI agents and agentic AI.

## Day 2 setup

On Windows PowerShell, from the project folder

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Add your Groq API key to the local `.env` file, then run

```powershell
.\.venv\Scripts\python.exe day02_demo.py
```

The demo makes five API calls. See [Day 2 notes](daily/day02.md) for the exercise. Keep `.env` private.
