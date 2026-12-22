# Day 2 — The AI Agent Development Lifecycle

**Challenge:** 14 Days of AI Agents — Phase 1  
**Project:** StudyBuddy  
**Learning domain:** AI agents and agentic AI

## Reading notes

The article compares introducing an agent into a system with onboarding a new employee. The comparison helped me see why an agent needs a clear role, limited access and ongoing review.

1. **Define the role.** Specify the goal, expected behavior and actions that need approval.
2. **Provide tools and data.** Give the agent access only to the resources it needs. Enforce permissions in the tools themselves.
3. **Evaluate before release.** Try normal requests, missing information and attempts to make the agent exceed its permissions.
4. **Coordinate work.** Use a defined workflow or delegate tasks when multiple steps or specialists are useful.
5. **Monitor and improve.** Record tool calls and outcomes, review failures and update the system when needed.

The article discusses an agent mesh as one approach to coordinating multiple agents. A small project can start with a single agent and a few tools.

## Applying this to StudyBuddy

My proposed first task is answering a question from study notes.

- **Input:** A student question and an approved collection of notes.
- **Tool:** Search the notes for relevant passages.
- **Action:** Answer using the passages and cite the source.
- **Boundary:** If the notes lack an answer, say so. Keep the tool read-only.
- **Review:** Check whether the cited passage supports the answer and record failed searches.

### Example walkthrough

A student asks how an agent uses a tool. StudyBuddy searches the notes, finds a relevant passage, and answers with a reference. If the search finds nothing useful, StudyBuddy asks for more material or says it cannot find the answer. This is a proposed flow, not a running implementation.

## What I learned

An agent needs a defined purpose, controlled access and a way to evaluate its actions. For StudyBuddy, I would start with read-only search and check source support before adding more tools.

## Reference

[TechRadar Pro — Agentic AI is breaking the traditional software development rules](https://www.techradar.com/pro/agentic-ai-is-breaking-the-traditional-software-development-rules)
