# Evaluate mathematical expression.

It is task solution for codewars:
[https://www.codewars.com/kata/52a78825cdfc2cfc87000005/python](https://www.codewars.com/kata/52a78825cdfc2cfc87000005/python)

## Demonstration:

```
python demo.py
```

## Tests:

You need a library pytest to run the tests:

```
pip install pytest
```
Run tests:
```
pytest
```
## Documentation

You can read documentation in docs directory.

You can generate the documentation yourself:

```
pip install pdoc
python -m pdoc . --output-dir docs --docformat google
```


## Solutions.

You can find 3 ways for task solution in files: rpn.py, recursive.py, stack_fly.py

## Tokenization.

You can see 3 ways for tokenization:

### Sequential character scan.

We just go through the expression and copy all the tokens in list.

### Regular expression.

this method is equal to the previous one in terms of processor and memory. But it's shorter to write, and it's more difficult to understand.

\d+(?:\.\d+)? - in the first part of the expression, we are looking for numbers with and without a dot.

[+\-*/()] - in the second part, we look for operators and parentheses

### Regular expression on fly

In the previous version, we created a token list. Now, we don't create a token list, but use a function to get the next token from a string. This is more efficient in terms of processor usage and memory.

\s* - we take into account spaces in the string to calculate the position correctly

## Reverse Polish notation(rpn).

It is classical solution. It work slow, but universal and useful for debug. We can see list of tokens and rpn list. We can easy add new operators.

In tokenization we use 'for'. It's slower than 'while', but more beautiful.
```
for i, token in enumerate(expression)
```

When creating the rpn we use 'previous' variable to find the unary minus. We use list for rpn and list for operators (to follow the order of mathematical operations).

To calculate the rpn, we use an additional list because pop in additional list is more efficient in terms of processor than insert in the middle of rpn list.

## Recursion

You can think that recursion is faster than rpn. But in python a large PyFrameObject is created at each step of the recursion. So this method may be a little faster, but with long expression it can be slower and we can have RecursionError(stack overflow).

In this method, we look that each operator has two operands (one for the unary minus). Each operand is an expression. And this expression we calculate recursively.

## Stack fly

This is the fastest method. It is look like rpn, but calculate on fly.

It have tokenisation without copy in other list. It does not add operators in rpn but calculate this operators on fly.