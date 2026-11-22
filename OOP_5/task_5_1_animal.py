"""Задача 5.1 — Animal, Dog, Cat, Cow."""
import pytest


def _check_name(name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("ім'я має бути непорожнім рядком")


class Animal:
    """Базова тварина: має ім'я та вміє «говорити» й представлятися."""

    def __init__(self, name):
        _check_name(name)
        self.name = name

    def speak(self):
        return "..."

    def intro(self):
        # використовує speak() реального типу об'єкта (поліморфізм)
        return f"{self.name} каже: {self.speak()}"


class Dog(Animal):
    """Собака."""

    def speak(self):
        return "Гав!"


class Cat(Animal):
    """Кішка."""

    def speak(self):
        return "Няв!"


class Cow(Animal):
    """Корова."""

    def speak(self):
        return "Му!"


# ---------------------------- тести ----------------------------

def test_speak_and_intro():
    assert Dog("Рекс").intro() == "Рекс каже: Гав!"
    assert Cat("Мурка").intro() == "Мурка каже: Няв!"
    assert Cow("Зірка").intro() == "Зірка каже: Му!"
    assert Animal("Невідомо").intro() == "Невідомо каже: ..."


def test_isinstance():
    d = Dog("Рекс")
    assert isinstance(d, Dog)
    assert isinstance(d, Animal)  # нащадок «є» предком
    assert not isinstance(d, Cat)
    assert type(d) is not Animal
    assert issubclass(Cow, Animal)


def test_polymorphism_in_list():
    zoo = [Dog("A"), Cat("B"), Cow("C")]
    assert [a.speak() for a in zoo] == ["Гав!", "Няв!", "Му!"]


@pytest.mark.parametrize("name", ["", "   ", None, 5])
def test_invalid_name(name):
    with pytest.raises(ValueError):
        Dog(name)  # конструктор предка валідує й для нащадків
