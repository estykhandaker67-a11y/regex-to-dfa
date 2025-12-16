# viz/visualize_nfa.py

from graphviz import Digraph

def visualize_nfa(nfa, filename="nfa"):
    dot = Digraph(comment="NFA", format="png")
    dot.attr(rankdir="LR")

    # Draw states
    for state in nfa.transitions.keys():
        shape = "doublecircle" if state == nfa.accept else "circle"
        dot.node(str(state), shape=shape)

    # Draw start arrow
    dot.node("", shape="none")
    dot.edge("", str(nfa.start))

    # Draw transitions
    for s in nfa.transitions:
        for sym in nfa.transitions[s]:
            for nxt in nfa.transitions[s][sym]:
                dot.edge(str(s), str(nxt), label=sym)

    dot.render(filename, view=False)
    return filename + ".png"
