"""
Lesson 4: Loops (Repeating Things)
==================================

A `for` loop repeats an action for each item in a sequence.

    total = 0
    for number in [1, 2, 3]:
        total = total + number   # total ends up 6

`range(n)` gives you the numbers 0, 1, 2, ... up to (but not including) n:

    for i in range(3):   # i is 0, then 1, then 2
        print(i)

A list is an ordered collection: [10, 20, 30]. You can loop over it,
ask for its len(), and add items.

Fill in each function. Then run:
  pytest tests/test_lesson_04_loops.py -v
"""


def sum_list(numbers):
    """Return the total of all numbers in the list.
    Hint: start total at 0, then add each number in a loop.
    sum_list([1, 2, 3]) -> 6."""
    # YOUR CODE HERE
    pass


def count_up_to(n):
    """Return a list of numbers from 1 up to and including n.
    count_up_to(4) -> [1, 2, 3, 4].
    Hint: range(1, n + 1) gives 1..n. You can wrap it in list(...)."""
    # YOUR CODE HERE
    pass


def count_vowels(text):
    """Return how many vowels (a, e, i, o, u) are in text.
    Assume lowercase. count_vowels("hello") -> 2.
    Hint: loop over each character; check if it's in "aeiou"."""
    # YOUR CODE HERE
    pass


def largest(numbers):
    """Return the biggest number in a non-empty list.
    Hint: track a "biggest so far" as you loop. Do not use the built-in max()."""
    # YOUR CODE HERE
    pass
