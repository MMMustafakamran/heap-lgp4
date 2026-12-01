# Doc: Tool Call Rendering, "The backend tool definition" (src/agents/tool_rendering_agent.py), verbatim
# up to get_weather, where the snippet ends. The ADDED: block at the bottom builds the graph the snippet
# never builds (FINDINGS.md #5).
from random import choice, randint

from langchain.agents import create_agent
from langchain.agents.middleware import AgentState, before_model
from langchain.tools import tool
from langchain_core.messages import AIMessage, ToolMessage
from langchain_openai import ChatOpenAI
from langgraph.runtime import Runtime
from copilotkit import CopilotKitMiddleware

# Multi-tool-per-question prompt.
#
# This backend serves the tool-rendering demos, whose JOB is to show the
# rendering patterns (per-tool, catch-all, default fallback). The agent
# may call multiple tools per turn when the user asks for them. The
# `roll_d20` tool accepts a deterministic `value` parameter so the
# aimock fixtures can script the exact dice sequence the e2e tests
# assert against.
SYSTEM_PROMPT = (
    "You are a travel & lifestyle concierge. Use the mock tools for "
    "weather, flights, stock prices, or d20 rolls when the user asks; "
    "otherwise reply in plain text. For flights, default origin to 'SFO' "
    "if the user only names a destination. Call multiple tools in one "
    "turn if asked. After tools return, summarize in one short sentence. "
    "Never fabricate data a tool could provide."
)


@tool
def get_weather(location: str) -> dict:
    """Get the current weather for a given location."""
    return {
        "city": location,
        "temperature": 68,
        "humidity": 55,
        "wind_speed": 10,
        "conditions": "Sunny",
    }


# ADDED: the snippet ends after get_weather and never builds an agent; built like the page's other
# create_agent calls (model, CopilotKitMiddleware), with the page's SYSTEM_PROMPT and tool.
graph = create_agent(  # ADDED: see above
    model=ChatOpenAI(reasoning_effort="none", model="gpt-6-luna"),  # ADDED: see above
    tools=[get_weather],  # ADDED: see above
    middleware=[CopilotKitMiddleware()],  # ADDED: see above
    system_prompt=SYSTEM_PROMPT,  # ADDED: see above
)  # ADDED: see above
