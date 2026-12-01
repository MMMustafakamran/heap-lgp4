# Doc: Shared State, "Wire CopilotKit middleware into your graph" (shared_state_read_write.py). The page
# shows only the create_agent(...) call at the bottom (verbatim); State Rendering shows the same call.
# ADDED: everything above it. The page never shows the imports, AgentState, set_notes or
# PreferencesInjectorMiddleware (FINDINGS.md #7); filled in with the shape the page describes (the agent
# writes `notes` with set_notes, the UI writes `preferences`, which reach the model as a system message).
import uuid  # ADDED: see above
from typing import Any, Awaitable, Callable, TypedDict  # ADDED: see above

from langchain.agents import AgentState as BaseAgentState, create_agent  # ADDED: see above
from langchain.agents.middleware import AgentMiddleware, ModelRequest, ModelResponse  # ADDED: see above
from langchain.tools import ToolRuntime, tool  # ADDED: see above
from langchain_core.messages import SystemMessage, ToolMessage  # ADDED: see above
from langchain_openai import ChatOpenAI  # ADDED: see above
from langgraph.types import Command  # ADDED: see above

from copilotkit import CopilotKitMiddleware  # ADDED: see above


class Preferences(TypedDict, total=False):  # ADDED: see above
    name: str
    tone: str
    language: str
    interests: list[str]


class AgentState(BaseAgentState):  # ADDED: see above
    preferences: Preferences
    notes: list[str]


@tool  # ADDED: see above
def set_notes(notes: list[str], runtime: ToolRuntime) -> Command:  # ADDED: see above
    """Replace the notes array in shared state with the full updated list."""
    return Command(
        update={
            "notes": notes,
            "messages": [
                ToolMessage(
                    content="Notes updated.",
                    name="set_notes",
                    id=str(uuid.uuid4()),
                    tool_call_id=runtime.tool_call_id,
                )
            ],
        }
    )


class PreferencesInjectorMiddleware(AgentMiddleware[AgentState, Any]):  # ADDED: see above
    """Adds the UI-written `preferences` to the model call as a system message."""

    state_schema = AgentState

    def _message(self, prefs: Preferences) -> SystemMessage | None:
        if not prefs:
            return None
        lines = ["The user has shared these preferences with you:"]
        for key in ("name", "tone", "language"):
            if prefs.get(key):
                lines.append(f"- {key}: {prefs[key]}")
        if prefs.get("interests"):
            lines.append(f"- interests: {', '.join(prefs['interests'])}")
        return SystemMessage(content="\n".join(lines))

    def wrap_model_call(self, request: ModelRequest, handler: Callable[[ModelRequest], ModelResponse]) -> ModelResponse:
        msg = self._message(request.state.get("preferences") or {})
        return handler(request if msg is None else request.override(messages=[msg, *request.messages]))

    async def awrap_model_call(
        self, request: ModelRequest, handler: Callable[[ModelRequest], Awaitable[ModelResponse]]
    ) -> ModelResponse:
        msg = self._message(request.state.get("preferences") or {})
        return await handler(request if msg is None else request.override(messages=[msg, *request.messages]))


# Doc (verbatim):
graph = create_agent(
    model=ChatOpenAI(reasoning_effort="none", model="gpt-6-luna"),
    tools=[set_notes],
    middleware=[CopilotKitMiddleware(), PreferencesInjectorMiddleware()],
    state_schema=AgentState,
    system_prompt=(
        "You are a helpful, concise assistant. "
        "The user's preferences are supplied via shared state and will be "
        "added as a system message at the start of every turn. Always "
        "respect them. "
        "When the user asks you to remember something, or when you observe "
        "something worth surfacing in the UI, call `set_notes` with the "
        "FULL updated list of short note strings (existing notes + new)."
    ),
)
