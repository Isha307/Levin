"""Run this to verify Phase 2 — full graph end to end."""
from graph.builder import build_graph
from graph.state import make_initial_state

def test_graph(message: str):
    print(f"\n📥 Input: {message}")
    print("-" * 50)

    graph = build_graph()
    state = make_initial_state(message)
    result = graph.invoke(state)

    print(result.get("response_message", "No response"))
    print("-" * 50)

if __name__ == "__main__":
    # Test 1 — simple meal
    test_graph("I had 2 scoops of protein powder and a large banana")

    # Test 2 — multiple items
    test_graph("Lunch was 200g chicken breast, 1 cup rice and a boiled egg")