from langgraph.graph import StateGraph, END
from graph.nodes.extractor import extraction_node
from graph.nodes.calculator import calculator_node
from graph.nodes.responder import responder_node

def route(state: dict) -> str:
    """Router — reads next_node from state to decide where to go."""
    return state.get("next_node", END)

def build_graph():
    graph = StateGraph(dict)

    # Register nodes
    graph.add_node("extractor",  extraction_node)
    graph.add_node("calculator", calculator_node)
    graph.add_node("respond",    responder_node)

    # Entry point
    graph.set_entry_point("extractor")

    # Edges
    graph.add_conditional_edges("extractor",  route, {
        "calculator": "calculator",
        END: END,
    })
    graph.add_conditional_edges("calculator", route, {
        "respond": "respond",
        END: END,
    })
    graph.add_edge("respond", END)

    return graph.compile()