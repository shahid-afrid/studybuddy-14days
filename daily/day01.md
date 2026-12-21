# Day 1 — Understanding AI Agents

**Challenge:** 14 Days of AI Agents — Phase 1  
**Project:** StudyBuddy  
**Learning domain:** AI agents and agentic AI

## 1. AI, machine learning, deep learning and generative AI

- **Artificial intelligence (AI):** Making computers perform tasks that normally require human intelligence.
- **Machine learning (ML):** A part of AI where computers learn patterns from data.
- **Deep learning (DL):** A part of machine learning that uses multi-layer neural networks.
- **Generative AI:** AI that can generate new content such as text, images, audio and code.

Generative AI is part of deep learning, which is part of machine learning, which is part of AI.

![AI, ML, DL and Generative AI relationship](../assets/day01-ai-circles.png)

## 2. AI chatbot vs AI agent

An AI chatbot mainly responds to questions and instructions. An AI agent can work toward a goal, decide on steps, use tools and take actions to complete a task.

**Example:** A chatbot can explain how to make a study timetable. An agent could check available time, create a timetable and add it to a calendar using tools.

## 3. How large language models work

A large language model (LLM) is trained on data to learn patterns in language. Given a prompt, it predicts the next token based on the tokens before it, then repeats that process to generate a response.

LLM training commonly includes pre-training on large text collections, followed by instruction tuning. Some models are further tuned using human feedback or preferences; the exact process varies by model.

- **Tokens:** Small pieces of text that a model processes. A token can be a word, part of a word or punctuation.
- **Context window:** The amount of information a model can consider while generating a response.
- **Hallucination:** Information that sounds convincing but is incorrect, unsupported or made up.

## 4. Practical experiments — checking AI answers

### Same question twice

**Question:** Explain Python lists with a simple real-world example.

- **Answer 1:** ChatGPT used a shopping list containing Milk, Bread and Eggs.
- **Answer 2:** ChatGPT used a fruit list containing Apple, Banana and Mango.

Both answers explained the same concept correctly, but the examples and wording differed. This showed me that a chatbot can give different responses to the same question.

### The confidence trap

I wanted to check whether AI models accept incorrect information or identify and correct false assumptions. I included incorrect historical information in the prompt:

> I read that Python was originally developed by Microsoft in 1995 and was first designed mainly for web development. Can you explain why Microsoft created it and how it became popular?

**Models tested:** ChatGPT, Google Gemini and Microsoft Copilot.

- **ChatGPT** said Microsoft did not create Python, named Guido van Rossum as its creator, and described Python as a general-purpose language.
- **Gemini** also corrected the assumptions and mentioned Microsoft’s later involvement in the Python ecosystem.
- **Copilot** corrected the false information and explained Python’s history and popularity.

| Check | ChatGPT | Gemini | Copilot |
| --- | --- | --- | --- |
| Corrected the Microsoft claim | Yes | Yes | Yes |
| Named Guido van Rossum | Yes | Yes | Yes |
| Corrected the timeline | Yes | Yes | Yes |
| Explained Python’s original purpose | Yes | Yes | Yes |
| Accepted the false assumptions | No | No | No |

All three corrected the false information. Their explanations differed in length and detail, but their main corrections agreed. **I did not observe a hallucination in these responses.** This does not mean models are always reliable; important claims still need checking.

### Local fact check

**Question:** Was the Deeniyat Tabligh Ijtema near Shanthiram Medical College in Nandyal held for three days, from December 17 to 19, 2026?

**ChatGPT’s answer:** No. It was a two-day gathering scheduled for December 17 and 18, 2026.

I checked a [Deccan Chronicle report](https://www.deccanchronicle.com/southern-states/andhra-pradesh/thousands-attend-2-day-ijtema-in-nandyal-2014941) published on December 17, 2026. It confirms the event dates as December 17 and 18. The question contained an incorrect assumption, but the answer matched the report; I did not find a hallucination in this check.

## 5. References

I cross-checked Python’s history using:

1. [Python General FAQ](https://docs.python.org/3/faq/general.html)
2. [Python History and License](https://docs.python.org/3/license.html)

## 6. StudyBuddy project direction

I chose **AI agents and agentic AI** as StudyBuddy’s learning domain. Python will remain my implementation language.

StudyBuddy will gradually become an AI-powered study assistant that helps students understand technical concepts and learn from their own study materials.

Planned capabilities:

- Explain technical concepts in simple language.
- Answer questions using uploaded learning documents.
- Summarize technical materials.
- Generate quizzes and practice questions.
- Use tools for useful study-related tasks.
- Maintain relevant learning context and progress.

These are planned features, not completed implementations. I’ll explore LLMs, prompts, APIs and tool calling, embeddings, vector databases, RAG and agent frameworks throughout the challenge.

## 7. Day 1 learnings

- AI, machine learning, deep learning and generative AI are related layers of a field.
- A chatbot responds; an agent can use tools and take steps toward a goal.
- LLMs generate responses through next-token prediction.
- Tokens and context windows affect how models process text.
- AI can sound confident and still be wrong, so important answers need verification.
- Different models may respond differently to the same prompt.

**My biggest takeaway:** Confidence does not guarantee accuracy. I should question and verify important information instead of trusting it automatically.

**Day 1 status:** Learning notes and practical experiments recorded. No hallucination was observed in the checks above.

**Next:** Day 2 — Continue exploring the fundamentals of AI agents.
