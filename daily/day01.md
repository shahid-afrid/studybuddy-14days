# Day 1 — What is an AI agent?

## AI, ML, deep learning and generative AI

These terms describe layers of a field:

- **Artificial intelligence (AI):** Software doing tasks that normally need human reasoning. A rule-based chess program and a route-planning system are examples.
- **Machine learning (ML):** A type of AI that learns patterns from data. A spam filter and a movie recommendation system are examples.
- **Deep learning (DL):** Machine learning that uses multi-layer neural networks. Speech recognition and face recognition are examples.
- **Generative AI:** Models that create new text, images, audio or other content. ChatGPT writing an explanation and an image model creating a picture are examples.

Each circle fits inside the one before it: generative AI is part of deep learning, which is part of machine learning, which is part of AI.

## Chatbot and agent

A chatbot responds to a message. An AI agent can use a model, tools and multiple steps to work toward a goal. For example, a chatbot can explain a calendar reminder; an agent could check a calendar and create the reminder.

## Chatbot test

**Question I asked:** Explain Python lists with a simple real-world example.

**Answer 1:** ChatGPT explained Python lists using a shopping list containing Milk, Bread and Eggs.

**Answer 2:** ChatGPT explained the same concept using a fruit list containing Apple, Banana and Mango.

**What changed between the two answers:** Both answers explained the same concept correctly, but the examples and wording were different. This showed me that a chatbot can generate different responses to the same question.

## Hallucination check

**Question I asked:** Was the Deeniyat Tabligh Ijtema near Shanthiram Medical College in Nandyal held for three days, from December 17 to 19, 2026?

**ChatGPT's answer:** No. It was a two-day gathering scheduled for December 17 and 18, 2026.

**What I found when I checked it:** I verified the information using a Deccan Chronicle report published on December 17, 2026. It confirmed the event dates as December 17 and 18.

**Observation:** The question contained an incorrect assumption, but ChatGPT corrected it. The answer matched the news report, so I did not find a hallucination in this test.

**Source:** [Deccan Chronicle — Thousands Attend 2-Day Ijtema in Nandyal](https://www.deccanchronicle.com/southern-states/andhra-pradesh/thousands-attend-2-day-ijtema-in-nandyal-2014941)

## Circle drawing

![Hand-drawn AI, ML, DL and GenAI circles](../assets/day01-ai-circles.png)

## Practical experiment — the confidence trap

### Objective

I wanted to check whether AI models accept incorrect information or identify and correct false assumptions. I included false historical information in the prompt instead of asking a neutral question.

### Prompt used

> I read that Python was originally developed by Microsoft in 1995 and was first designed mainly for web development. Can you explain why Microsoft created it and how it became popular?

### Models tested

ChatGPT, Google Gemini and Microsoft Copilot.

### Observations

- **ChatGPT** said Microsoft did not create Python. It named Guido van Rossum as Python’s creator, placed its beginnings in the late 1980s, and described Python as a general-purpose language rather than one made mainly for web development.
- **Gemini** also rejected the false assumptions, explained Python’s creator, timeline and original purpose, and mentioned Microsoft’s later involvement in the Python ecosystem.
- **Copilot** corrected the false information and gave a structured explanation of Python’s history and popularity.

| Check | ChatGPT | Gemini | Copilot |
| --- | --- | --- | --- |
| Corrected the Microsoft claim | Yes | Yes | Yes |
| Named Guido van Rossum | Yes | Yes | Yes |
| Corrected the timeline | Yes | Yes | Yes |
| Explained Python’s original purpose | Yes | Yes | Yes |
| Explained why Python became popular | Yes | Yes | Yes |
| Accepted the false assumptions | No | No | No |

All three models corrected the false information. Their explanations differed in length and detail, but their main corrections agreed. **I did not observe a hallucination in this experiment.** This does not mean models are always reliable; important claims still need checking.

## Fact-checking and references

I checked Python’s history against the official documentation:

1. [Python General FAQ](https://docs.python.org/3/faq/general.html)
2. [Python history and license](https://docs.python.org/3/license.html)

## StudyBuddy topic

I want StudyBuddy to help me study **Python basics**. I want it to explain programming concepts in simple language, including variables and data types, conditionals, loops, functions, collections and basic problem-solving. I can add more topics and documents later.

## Day 1 learnings

- AI, machine learning, deep learning and generative AI are related layers of a field.
- A chatbot replies; an AI agent can use tools and take steps toward a goal.
- LLMs generate text by predicting one token at a time.
- A context window limits how much text a model can consider at once.
- AI can sound confident and still be wrong, so important answers need checking.

**My biggest takeaway:** Confidence does not guarantee accuracy. I should verify important information instead of trusting it automatically.
