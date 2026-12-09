"""Tests for task 11.6."""
from dataclasses import FrozenInstanceError

import pytest

from task_11_6_shapes import Rectangle, Shape, Square, stretch, total_area


def test_stretch_keeps_its_promise():
    assert stretch(Rectangle(2, 3)).area() == 20


def test_original_is_not_mutated():
    rect = Rectangle(2, 3)
    stretch(rect)
    assert (rect.width, rect.height) == (2, 3)


def test_square_is_not_a_rectangle():
    assert not issubclass(Square, Rectangle)
    with pytest.raises(TypeError):
        stretch(Square(3))


def test_shapes_are_substitutable_where_it_makes_sense():
    shapes = [Rectangle(2, 3), Square(2)]
    assert all(isinstance(shape, Shape) for shape in shapes)
    assert total_area(shapes) == 10
    assert total_area([]) == 0


def test_shapes_are_immutable():
    with pytest.raises(FrozenInstanceError):
        Square(2).side = 5
    with pytest.raises(FrozenInstanceError):
        Rectangle(1, 1).width = 5


@pytest.mark.parametrize("bad", [0, -1, "2", None, True])
def test_invalid_sizes(bad):
    with pytest.raises(ValueError):
        Square(bad)
    with pytest.raises(ValueError):
        Rectangle(bad, 1)
