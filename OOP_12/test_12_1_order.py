"""Tests for task 12.1."""
import pytest

from task_12_1_order import Order
from task_12_1_order_line import OrderLine
from task_12_1_product import Product

PEN = Product("Pen", 2.5)
BOOK = Product("Book", 10)


def test_line_subtotal():
    assert OrderLine(PEN, 4).subtotal() == 10


def test_order_total_without_discount():
    order = Order()
    order.add_line(OrderLine(PEN, 4))
    order.add_line(OrderLine(BOOK, 1))
    assert order.total() == 20


def test_order_total_with_discount():
    order = Order(discount_pct=25)
    order.add_line(OrderLine(BOOK, 4))
    assert order.total() == pytest.approx(30)


def test_empty_order_and_full_discount():
    assert Order().total() == 0
    full = Order(100)
    full.add_line(OrderLine(BOOK, 1))
    assert full.total() == 0


def test_lines_are_not_exposed():
    order = Order()
    assert not hasattr(order, "lines")
    assert not hasattr(order, "calculate")


@pytest.mark.parametrize("make", [
    lambda: Product("", 1), lambda: Product("x", -1),
    lambda: OrderLine(PEN, 0), lambda: OrderLine("pen", 1),
    lambda: Order(-1), lambda: Order(101),
    lambda: Order().add_line("line"),
])
def test_invalid_input(make):
    with pytest.raises(ValueError):
        make()
