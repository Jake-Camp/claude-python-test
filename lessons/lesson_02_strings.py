"""
Lesson 2: Strings (Text)
========================

A string is text, written inside quotes:  "hello"  or  'hello'

Handy things you can do with strings:
  len("cat")          -> 3            (how many characters)
  "ab" + "cd"         -> "abcd"       (glue them together)
  "hi" * 3            -> "hihihi"     (repeat)
  "Hello".upper()     -> "HELLO"
  "Hello".lower()     -> "hello"
  name = "Sam"
  f"Hi {name}"        -> "Hi Sam"     (f-strings: drop variables right in)

Fill in each function. Replace `pass` with a `return`.
Then run:  pytest tests/test_lesson_02_strings.py -v
"""


def shout(text):
    """Return the text in ALL UPPERCASE.  shout("hi") -> "HI"."""
    # YOUR CODE HERE
    pass


def greeting(name):
    """Return a greeting like "Hello, Sam!" for the given name.
    Hint: an f-string makes this easy: f"Hello, {name}!"."""
    # YOUR CODE HERE
    pass


def string_length(text):
    """Return how many characters are in text.  Hint: len()."""
    # YOUR CODE HERE
    pass


def repeat(text, times):
    """Return text repeated `times` times.  repeat("ab", 3) -> "ababab"."""
    # YOUR CODE HERE
    pass


def first_character(text):
    """Return the first character of text.
    Hint: you can index a string with square brackets. text[0] is the first."""
    # YOUR CODE HERE
    pass
