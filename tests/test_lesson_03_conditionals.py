"""Tests for Lesson 3. Run:  pytest tests/test_lesson_03_conditionals.py -v"""

from lessons.lesson_03_conditionals import (
    is_even,
    larger,
    sign,
    can_vote,
    grade,
)


def test_is_even():
    assert is_even(4) is True
    assert is_even(7) is False
    assert is_even(0) is True


def test_larger():
    assert larger(3, 8) == 8
    assert larger(10, 2) == 10
    assert larger(5, 5) == 5


def test_sign():
    assert sign(5) == "positive"
    assert sign(-3) == "negative"
    assert sign(0) == "zero"


def test_can_vote():
    assert can_vote(18) is True
    assert can_vote(40) is True
    assert can_vote(17) is False


def test_grade():
    assert grade(95) == "A"
    assert grade(85) == "B"
    assert grade(72) == "C"
    assert grade(50) == "F"
    assert grade(90) == "A"
    assert grade(70) == "C"
