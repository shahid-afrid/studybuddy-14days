# AI agents: tools and the agent loop

Sources: [LangChain Agents](https://docs.langchain.com/oss/python/langchain/agents) · [OpenAI Agents guide](https://developers.openai.com/api/docs/guides/agents)

A tool gives an agent a defined way to do something, such as search, calculate, or read data. The model receives the tool's name and description, then may choose to call it with input. The tool returns a result that the model can use in its next step.

A simple agent loop looks like this:

1. Read the user’s request.
2. Decide whether a tool is needed.
3. Call the tool and receive its result.
4. Use the result to answer or choose another step.
5. Stop when the task is complete.

The loop can repeat, so tool use is more than a single fixed model reply. Tool permissions and limits matter because some tools can change or expose data.
