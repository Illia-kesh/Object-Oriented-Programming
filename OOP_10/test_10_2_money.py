"""Tests for task 10.2."""
from dataclasses import FrozenInstanceError

import pytest

from task_10_2_money import Money


def test_add_returns_a_new_object():
    first, second = Money(10), Money(5)
    total = first.add(second)
    assert total == Money(15)
    assert first == Money(10)
    assert total is not first


def test_money_is_hashable():
    assert len({Money(1), Money(1), Money(2)}) == 2
    assert {Money(5, "USD"): "five"}[Money(5, "USD")] == "five"


def test_fields_cannot_be_changed():
    money = Money(1)
    with pytest.raises(FrozenInstanceError):
        money.amount = 2


def test_default_currency():
    assert Money(1).currency == "UAH"


def test_different_currencies_cannot_be_added():
    with pytest.raises(ValueError):
        Money(1, "UAH").add(Money(1, "USD"))
    with pytest.raises(TypeError):
        Money(1).add(5)


@pytest.mark.parametrize("amount", [-1, "5", None, True, float("nan")])
def test_invalid_amount(amount):
    with pytest.raises(ValueError):
        Money(amount)


@pytest.mark.parametrize("currency", ["uah", "US", "USDX", "12A", None])
def test_invalid_currency(currency):
    with pytest.raises(ValueError):
        Money(1, currency)
