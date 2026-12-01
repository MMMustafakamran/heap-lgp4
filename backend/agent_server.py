# ADDED: one agent server for every guide page that shows a LangGraph agent (port 8313, harness port).
# No React Native page shows how to serve its graph next to the page; this follows the one page that does
# (Readables, "Serve the agent with FastAPI (Python)": add_langgraph_fastapi_endpoint + LangGraphAGUIAgent,
# with a checkpointer, since "ag-ui-langgraph reads thread state with graph.aget_state(...), which raises
# ValueError: No checkpointer set without a checkpointer"). Each page's graph is mounted at /<page-id>;
# the page runtimes (MyCopilotApp/runtime/pages-server.ts, 8312) reach it with an HttpAgent, as the
# FastAPI route of the LangGraph quickstart does.
# A doc module that fails to import is logged and its page's path stays unmounted (that page's runs then
# fail visibly), so one broken page never takes the other pages down.
import importlib
import logging
import traceback

from ag_ui_langgraph import add_langgraph_fastapi_endpoint
from copilotkit import LangGraphAGUIAgent
from fastapi import FastAPI
from langgraph.checkpoint.memory import MemorySaver

log = logging.getLogger("agent_server")
logging.basicConfig(level=logging.INFO)

app = FastAPI()

# page id -> (doc module, attribute holding the compiled graph)
GRAPHS: dict[str, tuple[str, str]] = {
    "frontend-tools": ("frontend_tools", "graph"),
    "tool-based": ("frontend_tools", "graph"),  # the page shows frontend_tools.py as its agent
    "tool-rendering": ("tool_rendering_agent", "graph"),
    # State Rendering shows shared_state_read_write.py (the notes agent) as its agent: FINDINGS.md #1.
    "state-rendering": ("shared_state_read_write", "graph"),
    "shared-state": ("shared_state_read_write", "graph"),
    "state-streaming": ("shared_state_streaming", "graph"),
    "agent-readonly": ("readonly_state_agent_context", "graph"),
    "human-in-the-loop": ("frontend_tools", "graph"),
    "use-interrupt": ("interrupt_agent", "graph"),
    "headless-interrupts": ("interrupt_agent", "graph"),
    "governed-actions-interrupt": ("governed_agent", "graph"),
    "readables-graph": ("readables_graph", "graph"),
    "guardrails": ("guardrails_agent", "agent"),
    "subagents": ("subagents", "graph"),
    "programmatic-control": ("frontend_tools", "graph"),
    "agent-config": ("agent_config_agent", "graph"),
}

for page, (module, attr) in GRAPHS.items():
    try:
        graph = getattr(importlib.import_module(module), attr)
        if graph.checkpointer is None:
            graph.checkpointer = MemorySaver()  # ADDED: the persistence the Readables page says FastAPI needs
        add_langgraph_fastapi_endpoint(
            app=app,
            agent=LangGraphAGUIAgent(name=page.replace("-", "_"), description=f"{page} page agent", graph=graph),
            path=f"/{page}",
        )
    except Exception:
        log.error("page %s: %s.%s failed to load, /%s not mounted\n%s", page, module, attr, page, traceback.format_exc())

# Configurable: the page's request-local build_agent(tenant_id), with a fixed tenant.
try:
    from configurable_main import build_agent

    add_langgraph_fastapi_endpoint(app=app, agent=build_agent("tenant-demo"), path="/configurable")
except Exception:
    log.error("page configurable failed to load, /configurable not mounted\n%s", traceback.format_exc())

# Readables (prebuilt agent): the page's own main.py app, mounted as is (it serves its agent at "/").
try:
    from readables_main import app as readables_app

    app.mount("/readables-prebuilt", readables_app)
except Exception:
    log.error("page readables-prebuilt failed to load\n%s", traceback.format_exc())
