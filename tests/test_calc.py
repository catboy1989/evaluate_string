import pytest
from stack_fly import calc as calc_stack_fly
from rpn import calc as calc_rpn
from recursive import calc as calc_recursive

expressions = [
    ("1 + 1", 2),
    ("8/16", 0.5),
    ("3 -(-1)", 4),
    ("2 + -2", 0),
    ("10- 2- -5", 13),
    ("(((10)))", 10),
    ("3 * 5", 15),
    ("-7 * -(6 / 3)", 14),
    ("(2 / (2 + 3.33) * 4) - -6", 7.5009),
    ("1+2*3", 7),
    ("(1+2)*3", 9),
    ("-5+3", -2),
    ("--5", 5),
    ("6+-(4)", 2),
    ("-7*-(6/3)", 14),
    ("10/2*3", 15.0),
    ("-71 - 5 - -48 / 47 / -20 - 39 + -15 / 20", -115.801),
]


@pytest.mark.parametrize("expr,expected", expressions)
@pytest.mark.parametrize("func", [
    calc_stack_fly,
    calc_rpn,
    calc_recursive
    ])
def test_expressions(func, expr, expected, tolerance=1e-3):
    result = func(expr)
    if tolerance:
        assert abs(result - expected) <= tolerance
    else:
        assert result == expected
