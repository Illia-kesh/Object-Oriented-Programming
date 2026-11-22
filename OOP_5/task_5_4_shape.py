"""Задача 5.4 — Shape → Rectangle → Square."""
import math

import pytest


def _is_positive(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and x > 0


class Shape:
    """Абстрактна фігура: має назву та площу (її задають нащадки)."""

    def __init__(self, name):
        self.name = name

    def area(self):
        raise NotImplementedError("площу визначає нащадок")

    def describe(self):
        return f"{self.name}: площа {self.area()}"


class Rectangle(Shape):
    """Прямокутник. Сторони незмінні, щоб Square не порушував принцип Лісков."""

    def __init__(self, width, height, name="Прямокутник"):
        if not _is_positive(width) or not _is_positive(height):
            raise ValueError("сторони мають бути додатними числами")
        super().__init__(name)
        self._width = width
        self._height = height

    @property
    def width(self):
        return self._width

    @property
    def height(self):
        return self._height

    def area(self):
        return self._width * self._height


class Square(Rectangle):
    """Квадрат: прямокутник з однаковими сторонами."""

    def __init__(self, side):
        super().__init__(side, side, name="Квадрат")

    @property
    def side(self):
        return self._width


# ---------------------------- тести ----------------------------

def test_area():
    assert Rectangle(3, 4).area() == 12
    assert Square(5).area() == 25
    assert Rectangle(0.5, 4).area() == 2.0


def test_square_uses_rectangle_constructor():
    s = Square(4)
    assert (s.width, s.height, s.side) == (4, 4, 4)
    assert s.name == "Квадрат"


def test_describe_extends_base():
    assert Rectangle(2, 3).describe() == "Прямокутник: площа 6"
    assert Square(3).describe() == "Квадрат: площа 9"


def test_isinstance():
    s = Square(2)
    assert isinstance(s, Square)
    assert isinstance(s, Rectangle)
    assert isinstance(s, Shape)
    assert not isinstance(Rectangle(1, 2), Square)


def test_sides_are_read_only():
    s = Square(2)
    with pytest.raises(AttributeError):
        s.width = 10  # інакше квадрат «зламався б» (LSP)


def test_shape_is_abstract():
    with pytest.raises(NotImplementedError):
        Shape("x").area()


@pytest.mark.parametrize("w, h", [(0, 1), (1, -1), ("a", 1), (1, None), (True, 1)])
def test_invalid_rectangle(w, h):
    with pytest.raises(ValueError):
        Rectangle(w, h)


@pytest.mark.parametrize("side", [0, -3, "2", None])
def test_invalid_square(side):
    with pytest.raises(ValueError):
        Square(side)
