# Doc: Configurable, "Trusted graph execution settings", Python tab (main.py): build_agent, verbatim.
# `graph` is the reader's own graph (the page never defines one); here it is the guide pages'
# frontend_tools.py graph. agent_server.py serves build_agent("tenant-demo") at /configurable.
from frontend_tools import graph  # ADDED: the reader's existing graph (the page uses `graph` without defining it)

from copilotkit import LangGraphAGUIAgent

def build_agent(tenant_id: str) -> LangGraphAGUIAgent:
    return LangGraphAGUIAgent(
        name="sample_agent",
        description="Tenant-scoped agent",
        graph=graph,
        config={
            "configurable": {"tenant_id": tenant_id},
            "recursion_limit": 50,
        },
    )
