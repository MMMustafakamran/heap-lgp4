# Doc: Governed Action Approval UI, "Inline approval with useInterrupt" (agent.py), verbatim. The page
# shows only the send_email tool: deliver_email ("your own email client") and the agent around the tool
# are ADDED (FINDINGS.md #12).
import hashlib
import json

from langchain_core.tools import tool
from langgraph.types import interrupt

from langchain.agents import create_agent  # ADDED: the agent the page never builds (see bottom)
from langchain_openai import ChatOpenAI  # ADDED: see above
from copilotkit import CopilotKitMiddleware  # ADDED: see above

SENT: list[dict] = []  # ADDED: stand-in mailbox for deliver_email


def deliver_email(to: str, subject: str, body: str) -> None:  # ADDED: "your own email client", a stand-in
    SENT.append({"to": to, "subject": subject, "body": body})  # ADDED: see above


@tool
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email. The user must approve it first."""
    arguments = {"to": to, "subject": subject, "body": body}
    action = {
        # Derive the id from the arguments: LangGraph runs the tool again on resume.
        "id": hashlib.sha256(json.dumps(arguments, sort_keys=True).encode()).hexdigest()[:16],
        "summary": f"Send an email to {to}",
        "tool": "send_email",
        "reference": "policy:outbound-email",
        "verdict": "require_approval",
        "arguments": arguments,
    }

    response = interrupt({"action": action})

    if (
        isinstance(response, dict)
        and response.get("approved")
        and response.get("actionId") == action["id"]
        and response.get("reference") == action["reference"]
    ):
        deliver_email(to, subject, body)  # your own email client
        return f"Email sent to {to}."

    return "The user did not approve this action. The email was not sent."


# ADDED: the agent that owns send_email (the page shows only the tool), built like the guide pages'
# create_agent calls.
graph = create_agent(  # ADDED: see above
    model=ChatOpenAI(reasoning_effort="none", model="gpt-6-luna"),  # ADDED: see above
    tools=[send_email],  # ADDED: see above
    middleware=[CopilotKitMiddleware()],  # ADDED: see above
    system_prompt=(  # ADDED: see above
        "You are a helpful, concise assistant. When the user asks you to send an email, call "
        "`send_email` right away: the tool itself asks the user to approve it, so never ask for "
        "confirmation in the chat."
    ),  # ADDED: see above
)  # ADDED: see above
