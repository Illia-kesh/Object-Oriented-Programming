"""Задача 6.6 — ситуативний поліморфізм: singledispatch і Calculator."""
from functools import singledispatch

import pytest


@singledispatch
def describe(x):
    """Опис значення залежно від його типу (за замовчуванням — будь-який об'єкт)."""
    return f"об'єкт {x}"


@describe.register(bool)  # bool — підклас int, тож реєструємо окремо
def _(x):
    return f"логічне {x}"


@describe.register(int)
def _(x):
    return f"ціле {x}"


@describe.register(float)
def _(x):
    return f"дробове {x}"


@describe.register(str)
def _(x):
    return f"рядок {x!r} довжиною {len(x)}"


@describe.register(list)
def _(x):
    return f"список із {len(x)} елементів"


@describe.register(dict)
def _(x):
    return f"словник із {len(x)} ключів"


def _is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


class Calculator:
    """Калькулятор: add() складає числа або склеює рядки."""

    def add(self, *args):
        """Без аргументів — 0; змішані типи — TypeError."""
        if not args:
            return 0
        if all(_is_number(a) for a in args):
            return sum(args)
        if all(isinstance(a, str) for a in args):
            return "".join(args)
        raise TypeError("усі аргументи мають бути або числами, або рядками")


if __name__ == "__main__":
    for value in [5, 2.5, "привіт", [1, 2, 3], {"a": 1}, None, True]:
        print(describe(value))
    calc = Calculator()
    print(calc.add(1, 2, 3.5), calc.add("a", "b", "c"))


# ---------------------------- тести ----------------------------

@pytest.mark.parametrize("value, expected", [
    (5, "ціле 5"),
    (2.5, "дробове 2.5"),
    ("abc", "рядок 'abc' довжиною 3"),
    ([1, 2], "список із 2 елементів"),
    ({"a": 1}, "словник із 1 ключів"),
    (None, "об'єкт None"),
    (True, "логічне True"),
    ((1, 2), "об'єкт (1, 2)"),
])
def test_describe(value, expected):
    assert describe(value) == expected


def test_describe_empty_values():
    assert describe([]) == "список із 0 елементів"
    assert describe({}) == "словник із 0 ключів"
    assert describe("") == "рядок '' довжиною 0"


def test_describe_subclass_uses_parent_implementation():
    class MyList(list):
        pass

    assert describe(MyList([1, 2, 3])) == "список із 3 елементів"


def test_calculator_numbers_and_strings():
    c = Calculator()
    assert c.add(1, 2, 3) == 6
    assert c.add(1, 2.5) == 3.5
    assert c.add("a", "b", "c") == "abc"
    assert c.add(5) == 5
    assert c.add("x") == "x"


def test_calculator_edge_cases():
    c = Calculator()
    assert c.add() == 0
    assert c.add(0, 0) == 0
    assert c.add("", "") == ""
    assert c.add(-1, 1) == 0


@pytest.mark.parametrize("args", [(1, "a"), ("a", 1), ([1], [2]), (None,), (True, 1), (1, None)])
def test_calculator_incompatible(args):
    with pytest.raises(TypeError):
        Calculator().add(*args)
