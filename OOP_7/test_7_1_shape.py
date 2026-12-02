"""Tests for task 7.1."""
import math

import pytest

from task_7_1_shape import Circle, Rect, Shape


def test_abstract_class_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Shape()


def test_subclass_missing_a_method_stays_abstract():
    class OnlyArea(Shape):
        def area(self):
            return 1

    with pytest.raises(TypeError):
        OnlyArea()


def test_subclass_with_all_methods_is_unlocked():
    class Dot(Shape):
        def area(self):
            return 0

        def perimeter(self):
            return 0

    assert Dot().describe() == "Dot: area=0.00, perimeter=0.00"


def test_rect_measures():
    rect = Rect(3, 4)
    assert rect.area() == 12
    assert rect.perimeter() == 14


def test_circle_measures():
    circle = Circle(2)
    assert circle.area() == pytest.approx(4 * math.pi)
    assert circle.perimeter() == pytest.approx(4 * math.pi)


def test_describe_is_shared_by_all_shapes():
    assert Rect(3, 4).describe() == "Rect: area=12.00, perimeter=14.00"
    assert Circle(1).describe() == "Circle: area=3.14, perimeter=6.28"
    assert Rect.describe is Shape.describe
    assert Circle.describe is Shape.describe


@pytest.mark.parametrize("bad", [0, -1, "3", None, True, float("nan")])
def test_invalid_sizes(bad):
    with pytest.raises(ValueError):
        Rect(bad, 1)
    with pytest.raises(ValueError):
        Rect(1, bad)
    with pytest.raises(ValueError):
        Circle(bad)
