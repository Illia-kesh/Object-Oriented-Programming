"""Tests for task 3.5."""
import pytest

from task_3_5_rectangle import Rectangle


def test_area_and_perimeter():
    rectangle = Rectangle(3, 4)
    assert rectangle.area == 12
    assert rectangle.perimeter == 14


def test_computed_values_follow_the_sides():
    rectangle = Rectangle(3, 4)
    rectangle.width = 10
    assert rectangle.area == 40
    assert rectangle.perimeter == 28


@pytest.mark.parametrize("bad", [0, -1, "3", None, True])
def test_invalid_sides(bad):
    with pytest.raises(ValueError):
        Rectangle(bad, 1)
    with pytest.raises(ValueError):
        Rectangle(1, bad)


def test_invalid_setter_keeps_the_old_value():
    rectangle = Rectangle(3, 4)
    with pytest.raises(ValueError):
        rectangle.height = -2
    assert rectangle.height == 4


def test_computed_properties_are_read_only():
    rectangle = Rectangle(1, 1)
    with pytest.raises(AttributeError):
        rectangle.area = 5
    with pytest.raises(AttributeError):
        rectangle.perimeter = 5


def test_float_sides():
    assert Rectangle(0.5, 2).area == 1.0
