# Doc: Agent Read-Only Context, "Wire read-only agent context into your graph"
# (readonly_state_agent_context.py). The create_agent(...) call is verbatim; the page shows no imports
# (FINDINGS.md #8).
from langchain.agents import create_agent  # ADDED: imports the page leaves out (as in frontend_tools.py)
from langchain_openai import ChatOpenAI  # ADDED: see above
from copilotkit import CopilotKitMiddleware  # ADDED: see above

graph = create_agent(
    model=ChatOpenAI(reasoning_effort="none", model="gpt-6-luna"),
    tools=[],
    middleware=[CopilotKitMiddleware()],
    system_prompt=(
        "You are a helpful, concise assistant. The frontend may provide "
        "read-only context about the user (e.g. name, timezone, recent "
        "activity) via the `useAgentContext` hook. Always consult that "
        "context when it is relevant — address the user by name if known, "
        "respect their timezone when mentioning times, and reference "
        "recent activity when it helps you answer. Keep responses short."
    ),
)
