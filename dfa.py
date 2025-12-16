#dfa.py
from collections import deque
from typing import Set, Dict, FrozenSet, Iterable, Tuple

class DFA:

    def __init__(self):

        self.start: FrozenSet[int]=frozenset()
        self.accept_states: Set[FrozenSet[int]]=set()
        self.transitions: dict[frozenset[int],dict[str,frozenset[int]]]={}
        self.states: Set[frozenset[int]]=set()
        self.alphabet: Set[str]=set()

    
def get_alphabet_from_nfa(nfa)->set[str]:

    alpha=set()
    for state in nfa.transitions:
        for sym in nfa.transitions[state]:
            if sym !='ε':
                alpha.add(sym)

    return alpha

def epsilon_closure(nfa,states: Iterable[int])-> set[int]:

    stack=list(states)
    closure=set(states)

    while stack:
        s=stack.pop()
        for nxt in nfa.transitions.get(s,{}).get('ε',set()):
            if nxt not in closure:
                closure.add(nxt)
                stack.append(nxt) 

    return closure

def move(nfa, states: Iterable[int],symbol:str)->set[int]:

    result=set()

    for s in states:
        for nxt in nfa.transitions.get(s,{}).get(symbol,set()):
            result.add(nxt)

    return result

def nfa_to_dfa(nfa)->DFA:

    dfa=DFA()
    dfa.alphabet=get_alphabet_from_nfa(nfa)

    start_closure=frozenset(epsilon_closure(nfa,[nfa.start]))
    dfa.start=start_closure

    queue=deque([start_closure])
    dfa.states.add(start_closure)
    dfa.transitions[start_closure]={}

    while queue:

        current=queue.popleft()
        dfa.transitions.setdefault(current,{})

        for sym in dfa.alphabet:

            moved=move(nfa,current,sym)
            target_closure=frozenset(epsilon_closure(nfa,moved))

            if target_closure not in dfa.states:

                dfa.states.add(target_closure)
                queue.append(target_closure)
                dfa.transitions.setdefault(target_closure,{})

            dfa.transitions[current][sym]=target_closure


    for comp in list(dfa.states):
        if nfa.accept in comp:
            dfa.accept_states.add(comp)

    return dfa


