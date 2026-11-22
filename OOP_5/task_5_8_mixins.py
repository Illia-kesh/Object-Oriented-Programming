"""Задача 5.8 — ReprMixin та EqMixin."""
import math

import pytest


class ReprMixin:
    """Автоматичний __repr__ за атрибутами об'єкта."""

    def __repr__(self):
        fields = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({fields})"


class EqMixin:
    """__eq__ за атрибутами (лише для об'єктів того самого типу).

    Через визначення __eq__ об'єкти стають нехешованими.
    """

    def __eq__(self, other):
        if type(self) is not type(other):
            return NotImplemented
        return vars(self) == vars(other)


class Point(ReprMixin, EqMixin):
    """Точка на площині."""

    def __init__(self, x, y):
        for v in (x, y):
            if not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v):
                raise ValueError("координати мають бути скінченними числами")
        self.x = x
        self.y = y


class Book(ReprMixin, EqMixin):
    """Книга: назва, автор, рік."""

    def __init__(self, title, author, year):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("назва має бути непорожнім рядком")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("автор має бути непорожнім рядком")
        if not isinstance(year, int) or isinstance(year, bool) or year <= 0:
            raise ValueError("рік має бути додатним цілим")
        self.title = title
        self.author = author
        self.year = year


# ---------------------------- тести ----------------------------

def test_repr():
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"
    assert repr(Book("Кобзар", "Шевченко", 1840)) == (
        "Book(title='Кобзар', author='Шевченко', year=1840)"
    )


def test_repr_roundtrip():
    p = Point(1.5, -2)
    b = Book("Кобзар", "Шевченко", 1840)
    assert eval(repr(p)) == p
    assert eval(repr(b)) == b


def test_eq_by_attributes():
    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) != Point(1, 3)
    assert Book("A", "B", 2000) == Book("A", "B", 2000)
    assert Book("A", "B", 2000) != Book("A", "B", 2001)


def test_eq_other_types():
    assert (Point(1, 2) == (1, 2)) is False
    assert (Point(1, 2) == Book("A", "B", 2000)) is False
    assert (Point(1, 2) == None) is False  # noqa: E711


def test_isinstance_mixins():
    p = Point(0, 0)
    assert isinstance(p, ReprMixin) and isinstance(p, EqMixin)
    assert [c.__name__ for c in Point.__mro__][:3] == ["Point", "ReprMixin", "EqMixin"]


def test_unhashable_because_of_eq():
    with pytest.raises(TypeError):
        hash(Point(1, 2))


@pytest.mark.parametrize("args", [("a", 1), (1, None), (float("nan"), 0), (True, 1)])
def test_invalid_point(args):
    with pytest.raises(ValueError):
        Point(*args)


@pytest.mark.parametrize("args", [("", "B", 2000), ("A", "", 2000), ("A", "B", 0), ("A", "B", "2000")])
def test_invalid_book(args):
    with pytest.raises(ValueError):
        Book(*args)
