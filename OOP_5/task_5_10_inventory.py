"""Задача 5.10 — Item, Weapon, Potion, Armor, Inventory."""
import math

import pytest


def _is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


class Item:
    """Предмет: назва та вага."""

    def __init__(self, name, weight):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("назва має бути непорожнім рядком")
        if not _is_number(weight) or weight < 0:
            raise ValueError("вага має бути невід'ємним числом")
        self.name = name
        self.weight = weight

    def describe(self):
        return f"{self.name} ({self.weight} кг)"


class Weapon(Item):
    """Зброя: додає шкоду."""

    def __init__(self, name, weight, damage):
        super().__init__(name, weight)
        if not _is_number(damage) or damage <= 0:
            raise ValueError("шкода має бути додатним числом")
        self.damage = damage

    def describe(self):
        return super().describe() + f", шкода {self.damage}"


class Potion(Item):
    """Зілля: додає обсяг лікування."""

    def __init__(self, name, weight, heal):
        super().__init__(name, weight)
        if not _is_number(heal) or heal <= 0:
            raise ValueError("лікування має бути додатним числом")
        self.heal = heal

    def describe(self):
        return super().describe() + f", лікування {self.heal}"


class Armor(Item):
    """Броня: додає захист."""

    def __init__(self, name, weight, defense):
        super().__init__(name, weight)
        if not _is_number(defense) or defense <= 0:
            raise ValueError("захист має бути додатним числом")
        self.defense = defense

    def describe(self):
        return super().describe() + f", захист {self.defense}"


class Inventory:
    """Інвентар: набір предметів із підрахунком ваги та пошуком за типом."""

    def __init__(self):
        self._items = []

    def add(self, item):
        if not isinstance(item, Item):
            raise TypeError(f"очікується Item, отримано {type(item).__name__}")
        self._items.append(item)

    def __len__(self):
        return len(self._items)

    def total_weight(self):
        return sum(i.weight for i in self._items)

    def of_type(self, cls):
        """Усі предмети, що є екземплярами cls (включно з нащадками)."""
        if not isinstance(cls, type) or not issubclass(cls, Item):
            raise TypeError("cls має бути класом-нащадком Item")
        return [i for i in self._items if isinstance(i, cls)]

    def strongest_weapon(self):
        """Зброя з найбільшою шкодою або None, якщо зброї немає."""
        weapons = self.of_type(Weapon)
        return max(weapons, key=lambda w: w.damage) if weapons else None


# ---------------------------- тести ----------------------------

@pytest.fixture
def inv():
    i = Inventory()
    i.add(Weapon("Меч", 3.5, 20))
    i.add(Weapon("Лук", 1.5, 35))
    i.add(Potion("Зілля", 0.5, 50))
    i.add(Armor("Щит", 5, 10))
    return i


def test_total_weight(inv):
    assert inv.total_weight() == pytest.approx(10.5)
    assert Inventory().total_weight() == 0  # порожній інвентар


def test_of_type(inv):
    assert [w.name for w in inv.of_type(Weapon)] == ["Меч", "Лук"]
    assert [p.name for p in inv.of_type(Potion)] == ["Зілля"]
    assert len(inv.of_type(Item)) == 4  # Item охоплює і всіх нащадків
    assert inv.of_type(Armor)[0].defense == 10


def test_strongest_weapon(inv):
    assert inv.strongest_weapon().name == "Лук"
    assert Inventory().strongest_weapon() is None
    only_potion = Inventory()
    only_potion.add(Potion("Зілля", 1, 10))
    assert only_potion.strongest_weapon() is None


def test_isinstance_and_describe():
    w = Weapon("Меч", 3, 20)
    assert isinstance(w, Weapon) and isinstance(w, Item)
    assert not isinstance(w, Potion)
    assert w.describe() == "Меч (3 кг), шкода 20"
    assert Potion("Зілля", 1, 5).describe() == "Зілля (1 кг), лікування 5"
    assert Armor("Щит", 5, 7).describe() == "Щит (5 кг), захист 7"


def test_inventory_rejects_non_items():
    i = Inventory()
    with pytest.raises(TypeError):
        i.add("меч")
    with pytest.raises(TypeError):
        i.of_type(str)
    with pytest.raises(TypeError):
        i.of_type("Weapon")
    assert len(i) == 0


@pytest.mark.parametrize("args", [("", 1), ("A", -1), ("A", "1"), (None, 1)])
def test_invalid_item(args):
    with pytest.raises(ValueError):
        Item(*args)


@pytest.mark.parametrize("cls", [Weapon, Potion, Armor])
def test_invalid_subclass_value(cls):
    with pytest.raises(ValueError):
        cls("X", 1, 0)
    with pytest.raises(ValueError):
        cls("X", 1, "5")
    with pytest.raises(ValueError):
        cls("", 1, 5)  # помилка від конструктора предка
