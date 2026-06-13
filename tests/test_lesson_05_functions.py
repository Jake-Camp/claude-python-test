"""Tests for Lesson 5. Run:  pytest tests/test_lesson_05_functions.py -v"""

from lessons.lesson_05_functions import (
    square,
    is_palindrome,
    fizzbuzz,
    factorial,
)


def test_square():
    assert square(5) == 25
    assert square(0) == 0
    assert square(-3) == 9


def test_is_palindrome():
    assert is_palindrome("racecar") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("noon") is True


def test_fizzbuzz():
    assert fizzbuzz(15) == "FizzBuzz"
    assert fizzbuzz(9) == "Fizz"
    assert fizzbuzz(10) == "Buzz"
    assert fizzbuzz(7) == "7"


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(4) == 24
    assert factorial(5) == 120
