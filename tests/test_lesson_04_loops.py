"""Tests for Lesson 4. Run:  pytest tests/test_lesson_04_loops.py -v"""

from lessons.lesson_04_loops import (
    sum_list,
    count_up_to,
    count_vowels,
    largest,
)


def test_sum_list():
    assert sum_list([1, 2, 3]) == 6
    assert sum_list([]) == 0
    assert sum_list([10, 20, 30]) == 60


def test_count_up_to():
    assert count_up_to(4) == [1, 2, 3, 4]
    assert count_up_to(1) == [1]
    assert count_up_to(0) == []


def test_count_vowels():
    assert count_vowels("hello") == 2
    assert count_vowels("xyz") == 0
    assert count_vowels("aeiou") == 5


def test_largest():
    assert largest([3, 7, 2]) == 7
    assert largest([10]) == 10
    assert largest([-5, -1, -9]) == -1
