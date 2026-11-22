"""Задача 6.3 — duck typing: Duck, Robot, Person без спільного предка."""
import pytest


class Duck:
    """Качка."""

    def quote(self):
        return "Кря!"


class Robot:
    """Робот."""

    def quote(self):
        return "Біп-буп"


class Person:
    """Людина."""

    def __init__(self, name, phrase):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("ім'я має бути непорожнім рядком")
        if not isinstance(phrase, str) or not phrase.strip():
            raise ValueError("фраза має бути непорожнім рядком")
        self.name = name
        self.phrase = phrase

    def quote(self):
        return f"{self.name}: {self.phrase}"


class Rock:
    """Камінь: не вміє говорити — quote() немає."""


def chorus(objs):
    """Збирає цитати від усіх, хто має викликаний quote(); решту пропускає."""
    quotes = []
    for obj in objs:
        quote = getattr(obj, "quote", None)
        if callable(quote):
            quotes.append(quote())
    return quotes


if __name__ == "__main__":
    print(chorus([Duck(), Robot(), Person("Іра", "Привіт!"), Rock(), 42]))


# ---------------------------- тести ----------------------------

def test_no_common_ancestor():
    for cls in (Duck, Robot, Person):
        assert cls.__mro__[1] is object  # єдиний предок — object


def test_chorus_collects_quotes():
    objs = [Duck(), Robot(), Person("Іра", "Привіт!")]
    assert chorus(objs) == ["Кря!", "Біп-буп", "Іра: Привіт!"]


def test_chorus_skips_objects_without_quote():
    objs = [Duck(), Rock(), 42, "рядок", None, Robot()]
    assert chorus(objs) == ["Кря!", "Біп-буп"]


def test_chorus_edge_cases():
    assert chorus([]) == []
    assert chorus([Rock(), Rock()]) == []
    assert chorus(iter([Duck()])) == ["Кря!"]  # працює з будь-яким ітерованим


def test_non_callable_quote_is_skipped():
    class Weird:
        quote = "не метод"

    assert chorus([Weird(), Duck()]) == ["Кря!"]


def test_any_object_with_quote_works():
    class Parrot:
        def quote(self):
            return "Поллі хоче крекер"

    assert chorus([Parrot()]) == ["Поллі хоче крекер"]


@pytest.mark.parametrize("args", [("", "x"), ("a", ""), (None, "x"), ("a", None)])
def test_invalid_person(args):
    with pytest.raises(ValueError):
        Person(*args)
