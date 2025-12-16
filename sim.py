#sim.py

def simulate_dfa(dfa, string:str)->bool:

    current=dfa.start

    for ch in string:

        if ch not in dfa.alphabet:

            return False
        
        current=dfa.transitions[current].get(ch,frozenset())

    return current in dfa.accept_states

