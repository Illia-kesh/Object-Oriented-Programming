"""Task 9.1: a hierarchy of bank exceptions."""


class BankError(Exception):
    """Base class for every bank-related error."""


class InsufficientFundsError(BankError):
    """Raised when a withdrawal exceeds the balance."""

    def __init__(self, balance, amount):
        super().__init__(f"balance {balance} is less than {amount}")
        self.balance = balance
        self.amount = amount


class InvalidAmountError(BankError, ValueError):
    """Raised when an amount is not a positive number."""


class AccountClosedError(BankError):
    """Raised when an operation hits a closed account."""
