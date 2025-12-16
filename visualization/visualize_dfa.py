# viz/visualize_dfa.py

from graphviz import Digraph

def visualize_dfa(dfa, filename="dfa"):
    dot = Digraph(comment="DFA", format="png")
    dot.attr(rankdir="LR")

    # Draw states
    for state in dfa.states:
        shape = "doublecircle" if state in dfa.accept_states else "circle"
        label = "{" + ",".join(str(s) for s in state) + "}"
        dot.node(str(state), label=label, shape=shape)

    # Start state pointer
    dot.node("", shape="none")
    dot.edge("", str(dfa.start))

    # Draw transitions
    for s in dfa.transitions:
        for sym, nxt in dfa.transitions[s].items():
            dot.edge(str(s), str(nxt), label=sym)

    dot.render(filename, view=False)
    return filename + ".png"
