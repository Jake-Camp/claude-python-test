"""
Lesson 5: Functions (Your Own Building Blocks)
==============================================

You've been filling in functions all along — now you'll write them from
scratch and combine ideas from earlier lessons.

A function is defined with `def`, takes inputs (parameters), and gives back
a result with `return`:

    def double(x):
        return x * 2

Functions can call other functions, use loops, and make decisions. That's
how real programs are built: small pieces working together.

Fill in each function. Then run:
  pytest tests/test_lesson_05_functions.py -v
"""


def square(n):
    """Return n multiplied by itself.  square(5) -> 25."""
    # YOUR CODE HERE
    pass


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards.
    is_palindrome("racecar") -> True,  is_palindrome("hello") -> False.
    Hint: text[::-1] gives you the string reversed."""
    # YOUR CODE HERE
    pass


def fizzbuzz(n):
    """The classic! Return:
       "FizzBuzz" if n is divisible by both 3 and 5
       "Fizz"     if divisible by 3
       "Buzz"     if divisible by 5
       otherwise the number itself, as a string (e.g. "7").
    Check the "both" case FIRST."""
    # YOUR CODE HERE
    pass


def factorial(n):
    """Return n! = 1 * 2 * 3 * ... * n.  factorial(4) -> 24.
    By definition factorial(0) is 1.
    Hint: a loop with a running product that starts at 1."""
    # YOUR CODE HERE
    pass
