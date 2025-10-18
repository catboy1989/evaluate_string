# u- - unary minus
PRIORITY = {'+': 1, '-': 1, '*': 2, '/': 2, 'u-': 3}
RIGHT_ASSOCIATION = {'u-'}


def calc(expression: str) -> float:
    """Calculate expression by tokenization, reverse polish notation.

    Args:
        expression (str): arithmetic expression with numbers and operators '+-*/()'

    Returns:
        float: calculation result
    """
    # tokenization
    tokens = []
    start = None

    for i, token in enumerate(expression):
        if token.isdigit() or token == '.':
            if start is None:
                start = i
            continue
        if start is not None:
            tokens.append(expression[start:i])
            start = None
        if token in '+-*/()':
            tokens.append(token)
        # spaces are ignored
    if start is not None:
        tokens.append(expression[start:])

    # reverse polish notation (rpn)
    rpn, stack = [], []
    previose = None

    for token in tokens:
        if token in "+-*/":
            if token == "-" and (previose is None or previose in "+-*/("):
                operator = "u-"
            else:
                operator = token
            while stack and stack[-1] in PRIORITY:
                top = stack[-1]
                if (operator not in RIGHT_ASSOCIATION and PRIORITY[operator] <= PRIORITY[top]) or \
                   (operator in RIGHT_ASSOCIATION and PRIORITY[operator] < PRIORITY[top]):
                    rpn.append(stack.pop())
                else:
                    break
            stack.append(operator)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while stack and stack[-1] != "(":
                rpn.append(stack.pop())
            stack.pop()
        else:
            rpn.append(float(token))
        previose = token
    while stack:
        rpn.append(stack.pop())

    # calculation
    i = 0
    while i < len(rpn):
        if rpn[i] == 'u-':
            stack[-1] *= -1
        elif rpn[i] == '+':
            stack[-2] = stack[-2] + stack[-1]
            stack.pop()
        elif rpn[i] == '-':
            stack[-2] = stack[-2] - stack[-1]
            stack.pop()
        elif rpn[i] == '*':
            stack[-2] = stack[-2] * stack[-1]
            stack.pop()
        elif rpn[i] == '/':
            stack[-2] = stack[-2] / stack[-1]
            stack.pop()
        else:
            stack.append(rpn[i])

        i += 1

    return stack[0]


__all__ = ["calc"]
