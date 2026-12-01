# Doc: Readables (Agent App Context), "Prebuilt agent" option, "Serve the agent with FastAPI (Python)"
# (main.py), verbatim. agent_server.py mounts this app at /readables-prebuilt; uvicorn.run below runs only
# when the file is started on its own.
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from ag_ui_langgraph import add_langgraph_fastapi_endpoint
from copilotkit import CopilotKitMiddleware, CopilotKitState, LangGraphAGUIAgent
from fastapi import FastAPI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
import uvicorn

load_dotenv()

graph = create_agent(
    model=ChatOpenAI(model="gpt-6-luna", reasoning_effort="none"),
    tools=[],  # Backend tools go here
    middleware=[CopilotKitMiddleware()],
    system_prompt="You are a helpful assistant.",
    state_schema=CopilotKitState,
    checkpointer=MemorySaver(),
)

app = FastAPI()

add_langgraph_fastapi_endpoint(
    app=app,
    agent=LangGraphAGUIAgent(
        name="sample_agent",
        description="An agent that reads context from the app.",
        graph=graph,
    ),
    path="/",
)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8123, reload=True)
