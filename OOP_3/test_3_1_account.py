"""Tests for task 3.1."""
import pytest

from task_3_1_account import BankAccount


def test_deposit_and_withdraw():
    account = BankAccount("Ann")
    account.deposit(100)
    account.withdraw(40)
    assert account.balance == 60
    assert account.owner == "Ann"


def test_balance_is_read_only():
    account = BankAccount("Ann")
    with pytest.raises(AttributeError):
        account.balance = 1000


def test_cannot_go_below_zero():
    account = BankAccount("Ann")
    account.deposit(10)
    with pytest.raises(ValueError):
        account.withdraw(10.01)
    account.withdraw(10)
    assert account.balance == 0


@pytest.mark.parametrize("bad", [0, -5, "10", None, True])
def test_invalid_amounts(bad):
    account = BankAccount("Ann")
    account.deposit(10)
    with pytest.raises(ValueError):
        account.deposit(bad)
    with pytest.raises(ValueError):
        account.withdraw(bad)
    assert account.balance == 10


def test_history_returns_a_copy():
    account = BankAccount("Ann")
    account.deposit(5)
    copy = account.history()
    copy.append(("hack", 1))
    copy.clear()
    assert account.history() == [("deposit", 5)]


def test_failed_operations_are_not_recorded():
    account = BankAccount("Ann")
    with pytest.raises(ValueError):
        account.withdraw(1)
    assert account.history() == []


def test_invalid_owner():
    with pytest.raises(ValueError):
        BankAccount("  ")
