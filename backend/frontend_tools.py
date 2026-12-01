# Doc: Frontend Tools, "Wire CopilotKit middleware into your graph" (frontend_tools.py), verbatim.
# The same file is the agent on Components as Tools, HITL Overview, Headless Interrupts and Programmatic Control.
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from copilotkit import CopilotKitMiddleware

graph = create_agent(
    model=ChatOpenAI(reasoning_effort="none", model="gpt-6-luna"),
    tools=[],
    middleware=[CopilotKitMiddleware()],
    system_prompt="You are a helpful, concise assistant.",
)
