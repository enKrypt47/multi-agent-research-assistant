from langgraph.graph import StateGraph, END
from utils.state import GraphState
from agents.researcher import researcher
from agents.summarizer import summarizer
from agents.critic import critic

builder = StateGraph(GraphState)

builder.add_node("researcher", researcher)
builder.add_node("summarizer", summarizer)
builder.add_node("critic", critic)

builder.set_entry_point("researcher")

builder.add_edge("researcher", "summarizer")
builder.add_edge("summarizer", "critic")

def route_after_critic(state):
    if "uncertain" in state["final"].lower():
        return "researcher"
    return END

builder.add_conditional_edges(
    "critic",
    route_after_critic
)

graph = builder.compile()