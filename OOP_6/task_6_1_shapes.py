"""Задача 6.1 — Shape, Circle, Rectangle, Triangle."""
import math

import pytest


def _is_positive(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and x > 0


class Shape:
    """Фігура: спільний інтерфейс area() та perimeter()."""

    def area(self):
        raise NotImplementedError

    def perimeter(self):
        raise NotImplementedError

    def __repr__(self):
        return f"{type(self).__name__}(area={self.area():.2f})"


class Circle(Shape):
    """Коло з радіусом r."""

    def __init__(self, r):
        if not _is_positive(r):
            raise ValueError("радіус має бути додатним числом")
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def perimeter(self):
        return 2 * math.pi * self.r


class Rectangle(Shape):
    """Прямокутник зі сторонами w і h."""

    def __init__(self, w, h):
        if not _is_positive(w) or not _is_positive(h):
            raise ValueError("сторони мають бути додатними числами")
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)


class Triangle(Shape):
    """Трикутник за трьома сторонами (має виконуватись нерівність трикутника)."""

    def __init__(self, a, b, c):
        if not all(_is_positive(s) for s in (a, b, c)):
            raise ValueError("сторони мають бути додатними числами")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("такий трикутник не існує")
        self.a, self.b, self.c = a, b, c

    def area(self):
        p = self.perimeter() / 2  # формула Герона
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

    def perimeter(self):
        return self.a + self.b + self.c


def total_area(shapes):
    """Сумарна площа фігур (без жодних перевірок типу)."""
    return sum(s.area() for s in shapes)


def largest(shapes):
    """Фігура з найбільшою площею."""
    if not shapes:
        raise ValueError("список фігур порожній")
    return max(shapes, key=lambda s: s.area())


def sort_by_area(shapes, reverse=False):
    """Новий список фігур, відсортований за площею."""
    return sorted(shapes, key=lambda s: s.area(), reverse=reverse)


if __name__ == "__main__":
    shapes = [Circle(1), Rectangle(2, 3), Triangle(3, 4, 5)]
    for s in shapes:
        print(f"{type(s).__name__}: S={s.area():.2f}, P={s.perimeter():.2f}")
    print("Сумарна площа:", round(total_area(shapes), 2))
    print("Найбільша:", largest(shapes))
    print("За зростанням:", sort_by_area(shapes))


# ---------------------------- тести ----------------------------

def test_areas_and_perimeters():
    assert Circle(1).area() == pytest.approx(math.pi)
    assert Circle(1).perimeter() == pytest.approx(2 * math.pi)
    assert Rectangle(2, 3).area() == 6 and Rectangle(2, 3).perimeter() == 10
    assert Triangle(3, 4, 5).area() == pytest.approx(6)
    assert Triangle(3, 4, 5).perimeter() == 12


def test_total_largest_sort():
    shapes = [Rectangle(2, 3), Circle(1), Triangle(3, 4, 5)]  # 6, 3.14, 6
    assert total_area(shapes) == pytest.approx(6 + math.pi + 6)
    assert total_area([]) == 0
    assert isinstance(largest([Circle(1), Rectangle(10, 10)]), Rectangle)
    ordered = sort_by_area(shapes)
    assert isinstance(ordered[0], Circle)
    assert [s.area() for s in sort_by_area(shapes, reverse=True)][0] == pytest.approx(6)
    assert len(shapes) == 3 and isinstance(shapes[0], Rectangle)  # вихідний список не змінено


def test_largest_empty():
    with pytest.raises(ValueError):
        largest([])


def test_base_is_abstract():
    with pytest.raises(NotImplementedError):
        Shape().area()
    with pytest.raises(NotImplementedError):
        Shape().perimeter()


@pytest.mark.parametrize("cls, args", [
    (Circle, (0,)), (Circle, (-1,)), (Circle, ("a",)),
    (Rectangle, (0, 1)), (Rectangle, (1, -1)), (Rectangle, (True, 1)),
    (Triangle, (1, 2, 3)), (Triangle, (1, 1, 5)), (Triangle, (0, 1, 1)), (Triangle, (1, 1, None)),
])
def test_invalid_shapes(cls, args):
    with pytest.raises(ValueError):
        cls(*args)
