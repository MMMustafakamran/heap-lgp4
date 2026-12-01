# Doc: Readables (Agent App Context), "Custom graph" option, "Consume the data in your LangGraph agent"
# (agent.py), verbatim. As published, AgentState's body is only a comment (a SyntaxError) and no graph is
# built from chat_node (FINDINGS.md #10): the two ADDED: parts below.
import json

from langchain_core.runnables import RunnableConfig
from langchain_core.messages import SystemMessage
from langchain_openai import ChatOpenAI
from copilotkit import CopilotKitState

from langgraph.graph import END, START, StateGraph  # ADDED: builds the graph (see bottom)


# add the agent state definition from the previous step
class AgentState(CopilotKitState):
    # ... Your defined state properties
    pass  # ADDED: the class body is only a comment as published (SyntaxError)


def chat_node(state: AgentState, config: RunnableConfig):
    # Extract the colleagues from CopilotKit context
    colleagues_context_item = next(
        (item for item in state["copilotkit"]["context"] if item.get("description") == "The current user's colleagues"),
        None
    )

    # The value is a JSON string, so parse it to read the fields
    colleagues = []
    if colleagues_context_item:
        colleagues = json.loads(colleagues_context_item["value"])

    # Now each entry is a dict, so colleague["name"] works
    colleague_list = ", ".join(f"{c['name']} ({c['role']})" for c in colleagues)

    # Provide the list of colleagues to the LLM
    system_message = SystemMessage(
        content=f"""You are a helpful assistant that can help emailing colleagues.
        The user's colleagues are: {colleague_list}"""
    )

    response = ChatOpenAI(model="gpt-6-luna", reasoning_effort="none").invoke(
        [system_message, *state["messages"]],
        config
    )

    return {
        **state,
        "messages": response,
    }


# ADDED: the page never builds a graph around chat_node; one node, START -> chat_node -> END.
builder = StateGraph(AgentState)  # ADDED: see above
builder.add_node("chat_node", chat_node)  # ADDED: see above
builder.add_edge(START, "chat_node")  # ADDED: see above
builder.add_edge("chat_node", END)  # ADDED: see above
graph = builder.compile()  # ADDED: see above
