"""Task 9.1: a bank account that raises the hierarchy's errors."""
from task_9_1_bank_errors import (
    AccountClosedError, InsufficientFundsError, InvalidAmountError,
)


def _check_amount(amount):
    """Raise InvalidAmountError unless amount is a positive number."""
    valid = isinstance(amount, (int, float)) and not isinstance(amount, bool)
    if not valid or amount <= 0:
        raise InvalidAmountError("amount must be a positive number")


class Account:
    """A simple account with a balance that can be closed."""

    def __init__(self, balance=0):
        if balance != 0:
            _check_amount(balance)
        self._balance = balance
        self._closed = False

    @property
    def balance(self):
        """Current balance."""
        return self._balance

    def _ensure_open(self):
        if self._closed:
            raise AccountClosedError("the account is closed")

    def deposit(self, amount):
        """Add money to the account."""
        self._ensure_open()
        _check_amount(amount)
        self._balance += amount

    def withdraw(self, amount):
        """Take money out; never lets the balance go negative."""
        self._ensure_open()
        _check_amount(amount)
        if amount > self._balance:
            raise InsufficientFundsError(self._balance, amount)
        self._balance -= amount

    def close(self):
        """Close the account for good."""
        self._closed = True


def main():
    """Catch every bank error through the base class."""
    try:
        Account(10).withdraw(50)
    except Exception as error:
        print(type(error).__name__, error)


if __name__ == "__main__":
    main()
