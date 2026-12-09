"""Tests for task 12.10."""
import pytest

from task_12_10_booking import BookingRepository
from task_12_10_controller import BookingController
from task_12_10_pricing import Standard, Vip
from task_12_10_session import BookingError, Session


def make(rule):
    session = Session("Dune", ["A1", "A2"], 100)
    repository = BookingRepository()
    return BookingController(session, rule, repository), repository


def test_successful_booking_is_saved():
    controller, repository = make(Standard())
    assert controller.book("A1") == {"ok": True, "seat": "A1", "price": 100}
    assert len(repository.all()) == 1
    assert repository.revenue() == 100


def test_vip_rule_changes_the_price():
    controller, repository = make(Vip())
    assert controller.book("A2")["price"] == 150
    assert repository.revenue() == 150


def test_taken_seat_becomes_an_error_reply():
    controller, repository = make(Standard())
    controller.book("A1")
    reply = controller.book("A1")
    assert reply["ok"] is False
    assert "taken" in reply["error"]
    assert len(repository.all()) == 1


def test_missing_seat_becomes_an_error_reply():
    controller, _ = make(Standard())
    reply = controller.book("Z9")
    assert reply == {"ok": False, "error": "seat 'Z9' does not exist"}


def test_session_raises_errors_by_itself():
    session = Session("Dune", ["A1"], 10)
    session.reserve("A1")
    with pytest.raises(BookingError):
        session.reserve("A1")
    with pytest.raises(BookingError):
        session.reserve("B1")


@pytest.mark.parametrize("title,seats,price", [
    ("", ["A1"], 10), ("X", [], 10), ("X", ["A1"], 0),
])
def test_invalid_session(title, seats, price):
    with pytest.raises(ValueError):
        Session(title, seats, price)
