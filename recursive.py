import re

TOKEN_PATTERN = re.compile(r"\d+(?:\.\d+)?|[+\-*/()]")


def calc(expression: str) -> float:
    """calculate expression by recursion

    Args:
        expression (str): arithmetic expression with numbers and operators '+-*/()'

    Returns:
        float: calculation result
    """

    # tokenization
    tokens = TOKEN_PATTERN.findall(expression)
    i = 0

    # addition and subtraction
    def parse_expression() -> float:
        nonlocal i
        result = parse_term()
        while i < len(tokens) and tokens[i] in '+-':
            operator = tokens[i]
            i += 1
            right_hand_side = parse_term()
            if operator == '+':
                result += right_hand_side
            else:
                result -= right_hand_side
        return result

    # multiplication and division
    def parse_term() -> float:
        nonlocal i
        result = parse_factor()
        while i < len(tokens) and tokens[i] in '*/':
            operator = tokens[i]
            i += 1
            right_hand_side = parse_factor()
            if operator == '*':
                result *= right_hand_side
            else:
                result /= right_hand_side
        return result

    # unary minus, parentheses, numbers
    def parse_factor() -> float:
        nonlocal i
        token = tokens[i]
        if token == '-':
            i += 1
            return -parse_factor()
        elif token == '(':
            i += 1
            result = parse_expression()
            i += 1
            return result
        else:
            i += 1
            return float(token)

    return parse_expression()


__all__ = ["calc"]
