"""Задача 6.10 — гра: Character, Warrior, Mage, Archer, battle()."""
import pytest


class Character:
    """Персонаж: ім'я та атака attack() -> шкода."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("ім'я має бути непорожнім рядком")
        self.name = name

    def attack(self):
        raise NotImplementedError


class Warrior(Character):
    """Воїн: завжди б'є на 10."""

    DAMAGE = 10

    def attack(self):
        return self.DAMAGE


class Mage(Character):
    """Маг: заклинання (25) коштує 10 мани; без мани б'є слабо (3)."""

    SPELL_DAMAGE = 25
    SPELL_COST = 10
    WEAK_DAMAGE = 3

    def __init__(self, name, mana=30):
        super().__init__(name)
        if not isinstance(mana, int) or isinstance(mana, bool) or mana < 0:
            raise ValueError("мана має бути невід'ємним цілим")
        self.mana = mana

    def attack(self):
        if self.mana >= self.SPELL_COST:
            self.mana -= self.SPELL_COST
            return self.SPELL_DAMAGE
        return self.WEAK_DAMAGE


class Archer(Character):
    """Лучник: постріл (15); промах визначає функція-«кубик» dice() -> 1..6 (промах при 1–2)."""

    DAMAGE = 15
    MISS_MAX = 2

    def __init__(self, name, dice):
        super().__init__(name)
        if not callable(dice):
            raise ValueError("dice має бути функцією")
        self.dice = dice

    def attack(self):
        return 0 if self.dice() <= self.MISS_MAX else self.DAMAGE


def battle(team, hp, max_rounds=1000):
    """Скільки раундів потрібно команді, щоб знищити ворога з hp.

    У кожному раунді атакує кожен член команди. Якщо команда не здатна
    завдати шкоди за max_rounds раундів — RuntimeError.
    """
    if not team:
        raise ValueError("команда порожня")
    if not all(isinstance(c, Character) for c in team):
        raise TypeError("усі члени команди мають бути Character")
    if not isinstance(hp, (int, float)) or isinstance(hp, bool) or hp <= 0:
        raise ValueError("hp має бути додатним числом")
    rounds = 0
    while hp > 0:
        if rounds >= max_rounds:
            raise RuntimeError("ворога не вдалося перемогти за відведену кількість раундів")
        rounds += 1
        hp -= sum(c.attack() for c in team)
    return rounds


if __name__ == "__main__":
    import random

    team = [Warrior("Конан"), Mage("Мерлін"), Archer("Робін", lambda: random.randint(1, 6))]
    print("Раундів:", battle(team, 200))


# ---------------------------- тести ----------------------------

def test_single_attacks():
    assert Warrior("W").attack() == 10
    assert Archer("A", lambda: 6).attack() == 15
    assert Archer("A", lambda: 3).attack() == 15   # межа: 3 — вже влучання
    assert Archer("A", lambda: 2).attack() == 0    # межа: 2 — ще промах
    assert Archer("A", lambda: 1).attack() == 0


def test_mage_spends_mana_then_weak():
    m = Mage("M", mana=20)
    assert [m.attack() for _ in range(4)] == [25, 25, 3, 3]
    assert m.mana == 0
    assert Mage("M", mana=0).attack() == 3
    assert Mage("M", mana=9).attack() == 3  # мани менше за вартість


def test_battle_rounds():
    assert battle([Warrior("W")], 25) == 3            # 10, 20, 30
    assert battle([Warrior("W")], 10) == 1            # рівно hp
    assert battle([Warrior("W"), Archer("A", lambda: 6)], 100) == 4   # по 25 за раунд
    # маг: 25, 25, 25, потім 3, 3 → hp 80 за 5 раундів
    assert battle([Mage("M")], 80) == 5


def test_battle_with_misses_via_fake_dice():
    rolls = iter([1, 1, 6])  # два промахи, потім влучання
    archer = Archer("A", lambda: next(rolls))
    assert battle([archer], 15) == 3


def test_battle_unwinnable():
    with pytest.raises(RuntimeError):
        battle([Archer("A", lambda: 1)], 10, max_rounds=5)


def test_isinstance_polymorphic_team():
    team = [Warrior("W"), Mage("M"), Archer("A", lambda: 6)]
    assert all(isinstance(c, Character) for c in team)
    assert not isinstance(team[0], Mage)
    assert sum(c.attack() for c in team) == 10 + 25 + 15


def test_battle_invalid_input():
    with pytest.raises(ValueError):
        battle([], 10)
    with pytest.raises(ValueError):
        battle([Warrior("W")], 0)
    with pytest.raises(ValueError):
        battle([Warrior("W")], -5)
    with pytest.raises(TypeError):
        battle([Warrior("W"), "не персонаж"], 10)


def test_invalid_characters():
    with pytest.raises(ValueError):
        Warrior("")
    with pytest.raises(ValueError):
        Mage("M", mana=-1)
    with pytest.raises(ValueError):
        Mage("", mana=5)  # помилка від конструктора предка
    with pytest.raises(ValueError):
        Archer("A", dice=6)  # не функція


def test_base_is_abstract():
    with pytest.raises(NotImplementedError):
        Character("X").attack()
