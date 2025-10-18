from stack_fly import calc as calc_stack_fly
from rpn import calc as calc_rpn
from recursive import calc as calc_recursive


def demo():
    """Demonstration of evaluate expression in command line interface.
    """
    user_input = input(
        'Please input correct expression with digits and operators: "+-*/()". '
        'For example: (2 / (2 + 3.33) * 4) - -6\n')
    try:
        print('Result of expression:', calc_stack_fly(user_input))
        # print('Result of expression:', calc_rpn(input))
        # print('Result of expression:', calc_recursive(input))
    except Exception:
        print('Invalid expression')


if __name__ == '__main__':
    demo()
