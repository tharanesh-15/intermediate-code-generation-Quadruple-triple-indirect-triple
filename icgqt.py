temp_count = 1

def new_temp():
    global temp_count
    temp = f"t{temp_count}"
    temp_count += 1
    return temp


def generate_icg(expression):
    """
    Assumes expression is space-separated:
    Example: A = B + C * D
    """
    tokens = expression.split()

    output = []
    stack = []

   
    precedence = {'+':1, '-':1, '*':2, '/':2}

    def infix_to_postfix(tokens):
        stack = []
        postfix = []

        for token in tokens:
            if token.isalnum():
                postfix.append(token)
            elif token == '(':
                stack.append(token)
            elif token == ')':
                while stack and stack[-1] != '(':
                    postfix.append(stack.pop())
                stack.pop()
            else:
                while (stack and stack[-1] != '(' and
                       precedence.get(stack[-1], 0) >= precedence[token]):
                    postfix.append(stack.pop())
                stack.append(token)

        while stack:
            postfix.append(stack.pop())

        return postfix

    
    lhs = tokens[0]
    rhs_tokens = tokens[2:]

    postfix = infix_to_postfix(rhs_tokens)

    eval_stack = []

    quadruples = []
    triples = []

    for token in postfix:
        if token.isalnum():
            eval_stack.append(token)
        else:
            op2 = eval_stack.pop()
            op1 = eval_stack.pop()

            temp = new_temp()
            eval_stack.append(temp)

           
            quadruples.append((token, op1, op2, temp))

            
            triples.append((token, op1, op2))

    
    result = eval_stack.pop()
    quadruples.append(('=', result, '', lhs))
    triples.append(('=', result, '', lhs))

    return quadruples, triples


def print_quadruples(quadruples):
    print("\nQuadruple Representation:")
    print("Index\tOp\tArg1\tArg2\tResult")
    for i, q in enumerate(quadruples):
        print(f"{i}\t{q[0]}\t{q[1]}\t{q[2]}\t{q[3]}")


def print_triples(triples):
    print("\nTriple Representation:")
    print("Index\tOp\tArg1\tArg2")
    for i, t in enumerate(triples):
        print(f"{i}\t{t[0]}\t{t[1]}\t{t[2]}")


def print_indirect_triples(triples):
    print("\nIndirect Triple Representation:")
    print("Pointer\tIndex")
    pointers = list(range(len(triples)))

    for i, p in enumerate(pointers):
        print(f"{i}\t{p}")

    print("\nActual Triples:")
    print_triples(triples)



expr = "A = B + C * D"

quad, triple = generate_icg(expr)

print("Input Expression:", expr)
print_quadruples(quad)
print_triples(triple)
print_indirect_triples(triple)