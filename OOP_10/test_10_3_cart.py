"""Tests for task 10.3."""
from dataclasses import dataclass

import pytest

from task_10_3_cart import Cart


def test_total():
    cart = Cart()
    cart.add("Pen", 2.5, 4)
    cart.add("Book", 10)
    assert cart.total() == pytest.approx(20)


def test_empty_cart():
    assert Cart().total() == 0


def test_two_carts_do_not_share_a_list():
    first, second = Cart(), Cart()
    first.add("Pen", 1)
    assert second.items == []
    assert first.items is not second.items


def test_mutable_default_is_forbidden():
    with pytest.raises(ValueError):
        @dataclass
        class Broken:
            items: list = []


@pytest.mark.parametrize("name,price,qty", [
    ("", 1, 1), ("x", -1, 1), ("x", "1", 1), ("x", 1, 0), ("x", 1, 1.5),
])
def test_invalid_items(name, price, qty):
    with pytest.raises(ValueError):
        Cart().add(name, price, qty)
