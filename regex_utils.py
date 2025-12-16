#regex_utils.py
import string

OPERATORS={'|','*','.','+'}
SYMBOLS=set(string.ascii_letters+string.digits)

def add_concat(regex: str) -> str:

    out=[]
    n=len(regex)
    for i, c1 in enumerate(regex):
        out.append(c1)
        if i+1 <n:
            c2=regex[i+1]

            if((c1 in SYMBOLS) or c1 in {'*','+',')'}) and \
              ((c2 in SYMBOLS) or c2=='('):
                
                out.append('.')

    return ''.join(out)




def precedence (op:str)-> int:

    if op in {'*','+'}:

        return 3

    if op =='.':

        return 2
    
    if op == '|':

        return 1
    
    return 0


def infix_to_postfix(regex:str) -> str:

    stack=[]
    output=[]

    for c in regex:
        if c in SYMBOLS:
            output.append(c)

        elif c =='(':
            stack.append(c)

        elif c== ')':

            while stack and stack[-1]!='(':

                output.append(stack.pop())

            stack.pop()            

        elif c in OPERATORS:
            if c=='*' or c=='+':
                while stack and precedence(stack[-1])>precedence(c):
                    output.append(stack.pop())

                stack.append(c)

            else:
                while stack and precedence(stack[-1])>=precedence(c):
                    output.append(stack.pop())

                stack.append(c)

        else:
            output.append(c)

    while stack:
        output.append(stack.pop())

    return ''.join(output)                        




