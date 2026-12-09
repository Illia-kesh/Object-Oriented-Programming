"""Task 3.1: BankAccount with a read-only balance."""
from validators import require_positive, require_text


class BankAccount:
    """An account whose balance can only change via deposit/withdraw."""

    def __init__(self, owner):
        self._owner = require_text(owner, "owner")
        self._balance = 0
        self._history = []

    @property
    def owner(self):
        """Account owner (read-only)."""
        return self._owner

    @property
    def balance(self):
        """Current balance (read-only)."""
        return self._balance

    def deposit(self, amount):
        """Add money to the account."""
        require_positive(amount, "amount")
        self._balance += amount
        self._history.append(("deposit", amount))

    def withdraw(self, amount):
        """Take money out; the balance never goes below zero."""
        require_positive(amount, "amount")
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount
        self._history.append(("withdraw", amount))

    def history(self):
        """A COPY of the operations list, so callers cannot change it."""
        return list(self._history)


def main():
    """Deposit, withdraw and print the history."""
    account = BankAccount("Ann")
    account.deposit(100)
    account.withdraw(30)
    print(account.balance, account.history())


if __name__ == "__main__":
    main()
