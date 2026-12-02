"""Tests for task 9.1."""
import pytest

from task_9_1_account import Account
from task_9_1_bank_errors import (
    AccountClosedError, BankError, InsufficientFundsError,
    InvalidAmountError,
)


def test_normal_operations():
    account = Account(100)
    account.deposit(50)
    account.withdraw(30)
    assert account.balance == 120


def test_insufficient_funds_carries_details():
    with pytest.raises(InsufficientFundsError) as info:
        Account(10).withdraw(50)
    assert (info.value.balance, info.value.amount) == (10, 50)


@pytest.mark.parametrize("bad", [0, -1, "5", None, True])
def test_invalid_amounts(bad):
    with pytest.raises(InvalidAmountError):
        Account(10).deposit(bad)
    with pytest.raises(InvalidAmountError):
        Account(10).withdraw(bad)


def test_closed_account():
    account = Account(10)
    account.close()
    with pytest.raises(AccountClosedError):
        account.deposit(1)
    with pytest.raises(AccountClosedError):
        account.withdraw(1)


def test_all_errors_share_one_base():
    errors = (InsufficientFundsError, InvalidAmountError, AccountClosedError)
    assert all(issubclass(error, BankError) for error in errors)
    assert issubclass(InvalidAmountError, ValueError)


def test_failed_withdraw_keeps_balance():
    account = Account(10)
    with pytest.raises(BankError):
        account.withdraw(99)
    assert account.balance == 10
