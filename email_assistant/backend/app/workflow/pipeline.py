from typing_extensions import TypedDict

from langgraph.graph import END, START, StateGraph

from app.agents.draft_agent import generate_draft
from app.agents.input_parser import parse_input
from app.agents.intent_agent import detect_intent
from app.agents.personalization_agent import personalize
from app.agents.review_agent import review_email
from app.agents.tone_agent import apply_tone
from app.memory.store import load_memory


class EmailState(TypedDict, total=False):
    message: str
    tone: str
    recipient: str
    context: str
    intent: str
    tone_instruction: str
    draft: str
    reviewed_draft: str


def parse_node(state: EmailState) -> EmailState:
    return parse_input(
        {
            "message": state.get("message", ""),
            "tone": state.get("tone", "formal"),
            "recipient": state.get("recipient", ""),
        }
    )


def intent_node(state: EmailState) -> EmailState:
    context = state.get("context", "")
    return {"intent": detect_intent(context)}


def tone_node(state: EmailState) -> EmailState:
    tone = state.get("tone", "formal")
    return {"tone_instruction": apply_tone(tone)}


def draft_node(state: EmailState) -> EmailState:
    draft = generate_draft(
        state.get("context", ""),
        state.get("tone_instruction", ""),
        state.get("recipient", ""),
    )
    return {"draft": draft}


def personalize_node(state: EmailState) -> EmailState:
    memory = load_memory()
    personalized = personalize(state.get("draft", ""), memory)
    return {"draft": personalized}


def review_node(state: EmailState) -> EmailState:
    reviewed = review_email(state.get("draft", ""))
    return {"reviewed_draft": reviewed}


builder = StateGraph(EmailState)
builder.add_node("parse", parse_node)
builder.add_node("detect_intent", intent_node)
builder.add_node("apply_tone", tone_node)
builder.add_node("generate_draft", draft_node)
builder.add_node("personalize_draft", personalize_node)
builder.add_node("review_draft", review_node)

builder.add_edge(START, "parse")
builder.add_edge("parse", "detect_intent")
builder.add_edge("detect_intent", "apply_tone")
builder.add_edge("apply_tone", "generate_draft")
builder.add_edge("generate_draft", "personalize_draft")
builder.add_edge("personalize_draft", "review_draft")
builder.add_edge("review_draft", END)

email_graph = builder.compile()


def run_pipeline(request: dict[str, str]) -> dict[str, str]:
    state = email_graph.invoke(
        {
            "message": request["message"],
            "tone": request.get("tone", "formal"),
            "recipient": request.get("recipient", ""),
        }
    )
    return {
        "draft": state.get("reviewed_draft", ""),
        "tone": state.get("tone", "formal"),
        "intent": state.get("intent", "unknown"),
    }
