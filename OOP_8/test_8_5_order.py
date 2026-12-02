"""Tests for task 8.5."""
from dataclasses import FrozenInstanceError

import pytest

from task_8_5_order import Order, OrderLine, Product

PEN = Product("Pen", 2.5)
NOTEBOOK = Product("Notebook", 10)


def test_add_and_total():
    order = Order()
    order.add(PEN, 4)
    order.add(NOTEBOOK)
    assert order.total() == pytest.approx(20)
    assert len(order.lines()) == 2


def test_same_product_is_merged():
    order = Order()
    order.add(PEN, 4)
    order.add(PEN, 2)
    assert order.lines() == (OrderLine(PEN, 6),)
    assert order.total() == pytest.approx(15)


def test_same_name_with_another_price_is_a_different_product():
    order = Order()
    order.add(Product("Pen", 2.5))
    order.add(Product("Pen", 3.0))
    assert len(order.lines()) == 2


def test_empty_order():
    order = Order()
    assert order.total() == 0
    assert order.lines() == ()


def test_lines_are_read_only():
    order = Order()
    order.add(PEN)
    lines = order.lines()
    with pytest.raises(AttributeError):
        lines.append(OrderLine(NOTEBOOK, 1))
    with pytest.raises(FrozenInstanceError):
        lines[0].qty = 100
    assert order.total() == pytest.approx(2.5)


def test_an_earlier_snapshot_does_not_change():
    order = Order()
    order.add(PEN)
    before = order.lines()
    order.add(PEN, 5)
    order.add(NOTEBOOK)
    assert before == (OrderLine(PEN, 1),)


@pytest.mark.parametrize("qty", [0, -1, 1.5, "2", None, True])
def test_invalid_quantity(qty):
    with pytest.raises(ValueError):
        Order().add(PEN, qty)


def test_invalid_product():
    with pytest.raises(TypeError):
        Order().add("Pen", 1)
    with pytest.raises(ValueError):
        Product("", 1)
    with pytest.raises(ValueError):
        Product("X", -1)
