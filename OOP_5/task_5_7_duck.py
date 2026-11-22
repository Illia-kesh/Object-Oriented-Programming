"""Задача 5.7 — множинне успадкування, MRO та кооперативний super()."""
import pytest


class Mover:
    """Корінь ієрархії: ланцюжок super() закінчується тут порожнім списком."""

    def move(self):
        return []


class Flyer(Mover):
    """Вміє літати."""

    def move(self):
        return ["літає"] + super().move()


class Swimmer(Mover):
    """Вміє плавати."""

    def move(self):
        return ["плаває"] + super().move()


class Walker(Mover):
    """Вміє ходити."""

    def move(self):
        return ["ходить"] + super().move()


class Duck(Flyer, Swimmer, Walker):
    """Качка: super() у кожному предку веде до наступного за MRO."""


def mro_names(cls):
    """Імена класів у порядку MRO."""
    return [c.__name__ for c in cls.__mro__]


if __name__ == "__main__":
    print(Duck.__mro__)
    print(Duck().move())


# ---------------------------- тести ----------------------------

def test_single_classes():
    assert Flyer().move() == ["літає"]
    assert Swimmer().move() == ["плаває"]
    assert Walker().move() == ["ходить"]


def test_duck_collects_all_ways():
    assert Duck().move() == ["літає", "плаває", "ходить"]


def test_mro_order():
    assert mro_names(Duck) == ["Duck", "Flyer", "Swimmer", "Walker", "Mover", "object"]
    assert Duck.__mro__[1] is Flyer  # метод береться з першого предка


def test_isinstance():
    d = Duck()
    assert isinstance(d, Duck)
    assert isinstance(d, Flyer) and isinstance(d, Swimmer) and isinstance(d, Walker)
    assert isinstance(d, Mover)
    assert not isinstance(Flyer(), Swimmer)


def test_class_order_changes_result():
    class Penguin(Walker, Swimmer):
        """Пінгвін: інший порядок предків — інший порядок способів."""

    assert Penguin().move() == ["ходить", "плаває"]
    assert "Flyer" not in mro_names(Penguin)
