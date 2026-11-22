"""Задача 5.5 — Account, SavingsAccount, CheckingAccount."""
import math

import pytest


def _is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


class InsufficientFundsError(Exception):
    """Недостатньо коштів на рахунку."""


class Account:
    """Банківський рахунок: баланс, поповнення й зняття."""

    def __init__(self, balance=0):
        if not _is_number(balance) or balance < 0:
            raise ValueError("початковий баланс має бути невід'ємним числом")
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @staticmethod
    def _validate_amount(amount):
        if not _is_number(amount) or amount <= 0:
            raise ValueError("сума має бути додатним числом")

    def deposit(self, amount):
        self._validate_amount(amount)
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        self._validate_amount(amount)
        if amount > self._balance:
            raise InsufficientFundsError("недостатньо коштів")
        self._balance -= amount
        return self._balance


class SavingsAccount(Account):
    """Накопичувальний рахунок із відсотковою ставкою (частка: 0.05 = 5 %)."""

    def __init__(self, balance=0, rate=0.05):
        super().__init__(balance)
        if not _is_number(rate) or not 0 <= rate <= 1:
            raise ValueError("відсоток має бути в межах від 0 до 1")
        self.rate = rate

    def add_interest(self):
        """Нараховує відсотки на баланс і повертає нараховану суму."""
        interest = self._balance * self.rate
        self._balance += interest
        return interest


class CheckingAccount(Account):
    """Поточний рахунок, що дозволяє овердрафт до ліміту."""

    def __init__(self, balance=0, overdraft_limit=0):
        super().__init__(balance)
        if not _is_number(overdraft_limit) or overdraft_limit < 0:
            raise ValueError("ліміт овердрафту має бути невід'ємним числом")
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        self._validate_amount(amount)
        if amount > self._balance + self.overdraft_limit:
            raise InsufficientFundsError("перевищено ліміт овердрафту")
        self._balance -= amount
        return self._balance


# ---------------------------- тести ----------------------------

def test_account_deposit_withdraw():
    a = Account(100)
    assert a.deposit(50) == 150
    assert a.withdraw(150) == 0  # знімаємо рівно весь баланс (межа)
    with pytest.raises(InsufficientFundsError):
        a.withdraw(1)


def test_savings_interest():
    s = SavingsAccount(1000, 0.1)
    assert s.add_interest() == pytest.approx(100)
    assert s.balance == pytest.approx(1100)
    assert SavingsAccount(0, 0.5).add_interest() == 0
    assert s.withdraw(100) == pytest.approx(1000)  # успадкований withdraw


def test_checking_overdraft():
    c = CheckingAccount(100, overdraft_limit=500)
    assert c.withdraw(600) == -500  # рівно до межі ліміту
    with pytest.raises(InsufficientFundsError):
        c.withdraw(1)
    assert c.balance == -500  # невдале зняття нічого не змінило


def test_checking_without_overdraft_behaves_like_account():
    c = CheckingAccount(100)
    with pytest.raises(InsufficientFundsError):
        c.withdraw(101)


def test_isinstance():
    s, c = SavingsAccount(10), CheckingAccount(10)
    assert isinstance(s, Account) and isinstance(c, Account)
    assert not isinstance(s, CheckingAccount)
    assert not isinstance(c, SavingsAccount)


@pytest.mark.parametrize("balance", [-1, "10", None, True])
def test_invalid_balance(balance):
    with pytest.raises(ValueError):
        Account(balance)


@pytest.mark.parametrize("amount", [0, -5, "10", None])
def test_invalid_amount(amount):
    with pytest.raises(ValueError):
        Account(100).withdraw(amount)
    with pytest.raises(ValueError):
        CheckingAccount(100, 50).withdraw(amount)
    with pytest.raises(ValueError):
        Account(100).deposit(amount)


def test_invalid_subclass_args():
    with pytest.raises(ValueError):
        SavingsAccount(100, 1.5)
    with pytest.raises(ValueError):
        SavingsAccount(100, -0.1)
    with pytest.raises(ValueError):
        CheckingAccount(100, -1)
    with pytest.raises(ValueError):
        SavingsAccount(-100)  # помилка від конструктора предка
