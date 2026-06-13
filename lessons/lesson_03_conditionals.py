"""
Lesson 3: Conditionals (Making Decisions)
=========================================

`if` lets your code choose what to do based on a condition:

    if temperature > 30:
        return "hot"
    elif temperature > 15:
        return "warm"
    else:
        return "cold"

Comparison operators give you True or False:
  ==  equal       !=  not equal
  >   greater     <   less
  >=  greater-or-equal     <=  less-or-equal

You can combine conditions with `and`, `or`, and `not`.

Fill in each function. Then run:
  pytest tests/test_lesson_03_conditionals.py -v
"""


def is_even(n):
    """Return True if n is even, otherwise False.
    Hint: a number is even when n % 2 == 0."""
    # YOUR CODE HERE
    pass


def larger(a, b):
    """Return the larger of the two numbers. If they're equal, return either."""
    # YOUR CODE HERE
    pass


def sign(n):
    """Return "positive" if n > 0, "negative" if n < 0, "zero" if n == 0."""
    # YOUR CODE HERE
    pass


def can_vote(age):
    """Return True if age is 18 or older, otherwise False."""
    # YOUR CODE HERE
    pass


def grade(score):
    """Return a letter grade for a 0-100 score:
       90 and up -> "A"
       80-89     -> "B"
       70-79     -> "C"
       below 70  -> "F"
    """
    # YOUR CODE HERE
    pass
