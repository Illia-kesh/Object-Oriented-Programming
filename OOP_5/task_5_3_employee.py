"""Задача 5.3 — Employee, Manager, Developer, total_payroll."""
import math

import pytest


def _is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


class Employee:
    """Працівник: ім'я та ставка."""

    def __init__(self, name, rate):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("ім'я має бути непорожнім рядком")
        if not _is_number(rate) or rate < 0:
            raise ValueError("ставка має бути невід'ємним числом")
        self.name = name
        self.rate = rate

    def pay(self):
        return self.rate


class Manager(Employee):
    """Менеджер: ставка + бонус."""

    def __init__(self, name, rate, bonus):
        super().__init__(name, rate)
        if not _is_number(bonus) or bonus < 0:
            raise ValueError("бонус має бути невід'ємним числом")
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


class Developer(Employee):
    """Розробник: ставка + надбавка 10 % від ставки за кожен рівень."""

    LEVEL_ALLOWANCE = 0.1

    def __init__(self, name, rate, level):
        super().__init__(name, rate)
        if not isinstance(level, int) or isinstance(level, bool) or level < 0:
            raise ValueError("рівень має бути невід'ємним цілим")
        self.level = level

    def pay(self):
        return super().pay() + self.rate * self.LEVEL_ALLOWANCE * self.level


def total_payroll(employees):
    """Сума виплат усім працівникам зі списку."""
    total = 0
    for e in employees:
        if not isinstance(e, Employee):
            raise TypeError(f"очікується Employee, отримано {type(e).__name__}")
        total += e.pay()
    return total


# ---------------------------- тести ----------------------------

def test_pay():
    assert Employee("Ola", 3000).pay() == 3000
    assert Manager("Anna", 5000, 1000).pay() == 6000
    assert Developer("Bob", 4000, 3).pay() == pytest.approx(5200)
    assert Developer("Junior", 2000, 0).pay() == 2000  # граничний випадок: рівень 0


def test_total_payroll():
    staff = [Employee("Ola", 3000), Manager("Anna", 5000, 1000), Developer("Bob", 4000, 3)]
    assert total_payroll(staff) == pytest.approx(3000 + 6000 + 5200)
    assert total_payroll([]) == 0


def test_isinstance():
    m = Manager("Anna", 5000, 1000)
    assert isinstance(m, Manager) and isinstance(m, Employee)
    assert not isinstance(m, Developer)
    assert (m.name, m.rate, m.bonus) == ("Anna", 5000, 1000)


def test_total_payroll_rejects_non_employee():
    with pytest.raises(TypeError):
        total_payroll([Employee("Ola", 100), "не працівник"])


@pytest.mark.parametrize("args", [("", 100), ("A", -1), ("A", "100"), (None, 100)])
def test_invalid_employee(args):
    with pytest.raises(ValueError):
        Employee(*args)


def test_invalid_subclass_args():
    with pytest.raises(ValueError):
        Manager("A", 100, -1)
    with pytest.raises(ValueError):
        Developer("A", 100, -1)
    with pytest.raises(ValueError):
        Developer("A", 100, 1.5)
    with pytest.raises(ValueError):
        Manager("", 100, 10)  # помилка від конструктора предка
