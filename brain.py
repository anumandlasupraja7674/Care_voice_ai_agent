# AI Agent with LangGraph
from typing import TypedDict
from langgraph.graph import StateGraph, END
from app.tools.booking import get_available_slots, book_appointment
from app.memory.session import memory

class State(TypedDict):
    messages: list
    session_id: str
    intent: str
    language: str
    response: str

def detect_language(text: str) -> str:
    """Detect language from text"""
    text = text.lower()
    if any(w in text for w in ["namaste", "kaisa", "kaise", "accha", "hai"]):
        return "hi"
    if any(w in text for w in ["vanakkam", "sema", "nanba", "pannanum"]):
        return "ta"
    return "en"

def understand_intent(state: State):
    """Understand what user wants"""
    text = state["messages"][-1].content.lower()
    language = detect_language(text)
    session_id = state["session_id"]
    
    memory.save(session_id, "language", language)
    
    if "available" in text or "slot" in text or "time" in text:
        return {"intent": "check_slots", "language": language}
    elif "book" in text or "appointment" in text or "book" in text:
        return {"intent": "book", "language": language}
    elif "cancel" in text:
        return {"intent": "cancel", "language": language}
    else:
        return {"intent": "help", "language": language}

def handle_request(state: State):
    """Execute the requested action"""
    intent = state["intent"]
    session_id = state["session_id"]
    lang = state.get("language", "en")
    
    # Responses in different languages
    responses = {
        "check_slots": {
            "en": "Available slots today are: ",
            "hi": "Aaj available slots hain: ",
            "ta": "Indha vela available iruku: "
        },
        "book": {
            "en": "Sure! Please tell me the doctor and time you prefer.",
            "hi": "Zaroor! Bataiye doctor aur time kaisa chahiye.",
            "ta": "Sila! Doctor and vela puriya."
        },
        "help": {
            "en": "I can help you check slots or book appointments. What would you like?",
            "hi": "Main aapki slot check karne ya booking karne mein madad kar sakta hoon. Aap kya chahiye?",
            "ta": "Slot check pannanum ya booking pannanum nu help pannuren."
        }
    }
    
    # Get the appropriate response
    intents = responses.get(intent, responses["help"])
    prefix = intents.get(lang, intents["en"])
    
    if intent == "check_slots":
        slots = get_available_slots("dr_armaan")
        slots_text = ", ".join(slots)
        return {"response": prefix + slots_text}
    
    return {"response": prefix}

# Build the graph
graph = StateGraph(State)
graph.add_node("understand", understand_intent)
graph.add_node("handle", handle_request)
graph.set_entry_point("understand")
graph.add_edge("understand", "handle")
graph.add_edge("handle", END)

agent = graph.compile()