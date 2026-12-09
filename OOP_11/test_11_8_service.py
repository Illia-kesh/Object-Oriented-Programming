"""Tests for task 11.8 (fakes instead of real infrastructure)."""
import pytest

from task_11_8_ports import FakeNotifier, InMemoryRepository
from task_11_8_service import Order, OrderService


@pytest.fixture
def parts():
    repository, notifier = InMemoryRepository(), FakeNotifier()
    return OrderService(repository, notifier), repository, notifier


def test_place_saves_and_notifies(parts):
    service, repository, notifier = parts
    order = Order(1, 99.5)
    service.place(order)
    assert repository.orders == [order]
    assert notifier.messages == ["Order 1 placed"]


def test_invalid_order_changes_nothing(parts):
    service, repository, notifier = parts
    with pytest.raises(ValueError):
        service.place(Order(2, 0))
    assert repository.orders == [] and notifier.messages == []


def test_dependencies_must_be_abstractions():
    with pytest.raises(TypeError):
        OrderService("db", FakeNotifier())
    with pytest.raises(TypeError):
        OrderService(InMemoryRepository(), "mail")


def test_several_orders_keep_their_order(parts):
    service, repository, _ = parts
    service.place(Order(1, 1))
    service.place(Order(2, 2))
    assert [o.order_id for o in repository.orders] == [1, 2]
