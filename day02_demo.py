import sys

from studybuddy.llm import get_llm

QUESTION = "Explain what an LLM is in 3 short lines."
TEACHER = "You are a patient teacher for absolute beginners."

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for role, system, temperature in [
        ("Patient teacher", TEACHER, 0.3),
        ("Strict examiner", "You are a strict examiner. Be precise and concise.", 0.3),
        ("Cricket friend", "You are a friendly tutor who explains using cricket examples.", 0.3),
        ("Teacher at temperature 0", TEACHER, 0),
        ("Teacher at temperature 1", TEACHER, 1),
    ]:
        reply = get_llm(temperature).invoke([("system", system), ("human", QUESTION)])
        print(f"\n{role}\n{reply.content}")
