"""Tests for Lesson 2. Run:  pytest tests/test_lesson_02_strings.py -v"""

from lessons.lesson_02_strings import (
    shout,
    greeting,
    string_length,
    repeat,
    first_character,
)


def test_shout():
    assert shout("hi") == "HI"
    assert shout("Hello World") == "HELLO WORLD"


def test_greeting():
    assert greeting("Sam") == "Hello, Sam!"
    assert greeting("Jake") == "Hello, Jake!"


def test_string_length():
    assert string_length("cat") == 3
    assert string_length("") == 0
    assert string_length("python") == 6


def test_repeat():
    assert repeat("ab", 3) == "ababab"
    assert repeat("x", 5) == "xxxxx"
    assert repeat("hi", 0) == ""


def test_first_character():
    assert first_character("dog") == "d"
    assert first_character("Apple") == "A"
