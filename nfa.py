#nfa.py

from collections import defaultdict

class NFA:

    def __init__(self,start,accept,transitions):

        self.start=start
        self.accept=accept
        self.transitions=transitions



class NFAStateCounter:

    def __init__(self):

        self.count=0

    def new(self):

        s=self.count
        self.count +=1
        return s
        
           
             
def build_nfa(postfix: str)->NFA:

    stack=[]
    counter=NFAStateCounter() 

    def create_transition():
        return defaultdict(lambda:defaultdict(set))            
    

    for c in postfix:

        if c.isalnum():
            #case 1: literal symbol
            s=counter.new()
            f=counter.new()

            transitions=create_transition()
            transitions[s][c].add(f)
            stack.append(NFA(s,f,transitions))

        #case 2: concatention
        elif c=='.':

            b=stack.pop()
            a=stack.pop()

            transitions=create_transition()
             #merge transitions
            for t in (a.transitions,b.transitions):
                for s in t:
                    for sym in t[s]:
                     transitions[s][sym] |= t[s][sym]

            # connect a.accept -> b.start (ε)
            transitions[a.accept]['ε'].add(b.start)

            stack.append(NFA(a.start,b.accept,transitions))
        #case 3: union
        elif c=='|':
                
                b=stack.pop()
                a=stack.pop()

                transitions=create_transition()
             #merge transitions
                for t in (a.transitions,b.transitions):
                  for s in t:
                    for sym in t[s]:
                        transitions[s][sym] |= t[s][sym]

                
                start=counter.new()
                accept=counter.new()

                transitions[start]['ε'].add(a.start)
                transitions[start]['ε'].add(b.start)
                transitions[a.accept]['ε'].add(accept)
                transitions[b.accept]['ε'].add(accept)

                stack.append(NFA(start,accept,transitions))


        elif c=="*":

            a=stack.pop()

            transitions=create_transition()

            for s in a.transitions:
                for sym in a.transitions[s]:

                    transitions[s][sym] |= a.transitions[s][sym]

            start=counter.new()
            accept=counter.new()

            transitions[start]['ε'].add(a.start)
            transitions[start]['ε'].add(accept)
            transitions[a.accept]['ε'].add(a.start)
            transitions[a.accept]['ε'].add(accept)

            stack.append(NFA(start,accept,transitions))

        elif c=="+":

                a=stack.pop()

                transitions=create_transition()

                for s in a.transitions:
                  for sym in a.transitions[s]:

                    transitions[s][sym] |= a.transitions[s][sym]

                start=counter.new()
                accept=counter.new()

                transitions[start]['ε'].add(a.start)
                transitions[a.accept]['ε'].add(a.start)
                transitions[a.accept]['ε'].add(accept)

                stack.append(NFA(start,accept,transitions))

        else:
            raise ValueError(f"Invalid Symbol in postfix: {c}")
        

    if len(stack)!=1:

        raise ValueError("Invalid postfix expression")

    return stack.pop()    