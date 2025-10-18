import re

TOKEN_PATTERN = re.compile(r"\s*(\d+(?:\.\d+)?|[+\-*/()])")
FLOAT_PATTERN = re.compile(r"^\d+(?:\.\d+)?$")
# u- - unary minus
PRIORITY = {'+': 1, '-': 1, '*': 2, '/': 2, 'u-': 3}
RIGHT_ASSOCIATION = {'u-'}


def calc(expression: str) -> float | int:
    """calculate expression by stack on fly

    Args:
        expression (str): arithmetic expression with numbers and operators '+-*/()'

    Returns:
        float | int: calculation result
    """

    def next_token(expression, position) -> tuple[str | None, int]:
        match_obj = TOKEN_PATTERN.match(expression, position)
        if not match_obj:
            return None, position
        return match_obj.group(1), match_obj.end()

    stack_numbers, stack_operators = [], []
    previose = None
    position = 0

    def apply_operator(operator: str) -> None:
        if operator == "u-":
            stack_numbers[-1] *= -1
        else:
            right_number = stack_numbers.pop()
            if operator == "+":
                stack_numbers[-1] += right_number
            elif operator == "-":
                stack_numbers[-1] -= right_number
            elif operator == "*":
                stack_numbers[-1] *= right_number
            elif operator == "/":
                stack_numbers[-1] /= right_number

    while next_token(expression, position)[0] is not None:
        token, position = next_token(expression, position)
        if token.isdigit():
            stack_numbers.append(int(token))
        elif FLOAT_PATTERN.match(token):
            stack_numbers.append(float(token))
        elif token in "+-*/":
            if token == "-" and (previose is None or previose in "+-*/("):
                op = "u-"
            else:
                op = token
            while stack_operators and stack_operators[-1] in PRIORITY:
                top = stack_operators[-1]
                if (op not in RIGHT_ASSOCIATION and PRIORITY[op] <= PRIORITY[top]) or \
                   (op in RIGHT_ASSOCIATION and PRIORITY[op] < PRIORITY[top]):
                    apply_operator(stack_operators.pop())
                else:
                    break
            stack_operators.append(op)
        elif token == "(":
            stack_operators.append(token)
        elif token == ")":
            while stack_operators and stack_operators[-1] != "(":
                apply_operator(stack_operators.pop())
            stack_operators.pop()
        previose = token
    while stack_operators:
        apply_operator(stack_operators.pop())
    return stack_numbers[0]


__all__ = ["calc"]
