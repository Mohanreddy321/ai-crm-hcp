from langgraph.graph import StateGraph
from tools import log_interaction

def agent_node(state):
    text = state["input"]

    data = {
        "doctor_name": "Dr. Demo",
        "product": "Medicine",
        "notes": text,
        "follow_up": "Next week"
    }

    return {"output": log_interaction(data)}

def build_graph():
    g = StateGraph(dict)
    g.add_node("agent", agent_node)
    g.set_entry_point("agent")
    g.set_finish_point("agent")
    return g.compile()