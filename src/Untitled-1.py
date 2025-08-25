def StringCalculate(expr):
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '**': 3}
    right_assoc = {'**'}
    processed = []

    # Insert explicit multiplication where needed
    i = 0
    while i < len(expr):
        c = expr[i]
        processed.append(c)
        if c == ')' and i + 1 < len(expr) and (expr[i + 1].isdigit() or expr[i + 1] == '('):
            processed.append('*')
        elif c.isdigit() and i + 1 < len(expr) and expr[i + 1] == '(': 
            processed.append('*')
        i += 1

    expr = ''.join(processed)
    output = []
    ops = []
    i = 0
    # Shunting Yard Algorithm for infix to postfix
    while i < len(expr):
        c = expr[i]
        if c.isdigit():
            num = c
            while i + 1 < len(expr) and expr[i + 1].isdigit():
                i += 1
                num += expr[i]
            output.append(int(num))
        elif c == '(':
            ops.append(c)
        elif c == ')':
            while ops and ops[-1] != '(': 
                output.append(ops.pop())
            if ops and ops[-1] == '(': 
                ops.pop()
        else:
            # Handle '**' operator
            if c == '*' and i + 1 < len(expr) and expr[i + 1] == '*':
                c = '**'
                i += 1
            while ops and ops[-1] != '(':
                top = ops[-1]
                if (precedence[top] > precedence[c]) or \
                   (precedence[top] == precedence[c] and c not in right_assoc):
                    output.append(ops.pop())
                else:
                    break
            ops.append(c)
        i += 1

    while ops:
        output.append(ops.pop())

    # Evaluate postfix expression
    stack = []
    for token in output:
        if isinstance(token, int):
            stack.append(token)
        else:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(a / b)
            elif token == '**':
                stack.append(a ** b)
    return stack[0]