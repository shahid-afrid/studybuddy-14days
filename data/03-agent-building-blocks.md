# AI agents: the parts around the model

Sources: [OpenAI Agents guide](https://developers.openai.com/api/docs/guides/agents) · [LangChain Agents](https://docs.langchain.com/oss/python/langchain/agents)

The model is one part of an agent. The surrounding setup, sometimes called a **harness**, provides instructions, tools and the context the model needs. Depending on the task, it may also manage conversation state, tool execution, approvals, and handoffs to a person or another agent.

- **Model:** interprets the request and proposes the next response or action.
- **Instructions:** describe the agent’s role, boundaries and goals.
- **Tools:** let it retrieve information or perform supported actions.
- **State or context:** carries useful information between steps or turns when the application supports it.
- **Orchestration:** runs the steps, handles tool results and decides when execution is finished.

Not every agent needs every feature. Start with the pieces the task requires, then add complexity only when it solves a real problem.
