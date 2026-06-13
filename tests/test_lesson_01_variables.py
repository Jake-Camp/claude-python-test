"""Tests for Lesson 1. Run:  pytest tests/test_lesson_01_variables.py -v"""

from lessons.lesson_01_variables import (
    add,
    rectangle_area,
    remainder,
    average_of_three,
)


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(100, 250) == 350


def test_rectangle_area():
    assert rectangle_area(4, 5) == 20
    assert rectangle_area(3, 3) == 9
    assert rectangle_area(10, 1) == 10


def test_remainder():
    assert remainder(7, 3) == 1
    assert remainder(10, 5) == 0
    assert remainder(9, 4) == 1


def test_average_of_three():
    assert average_of_three(3, 3, 3) == 3
    assert average_of_three(2, 4, 6) == 4
    assert average_of_three(10, 20, 30) == 20
