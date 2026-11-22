"""Задача 6.4 — платіжні методи."""
import math

import pytest


class PaymentMethod:
    """Платіжний метод: fee() — комісія, pay() — (списано, комісія)."""

    def fee(self, amount):
        raise NotImplementedError

    def pay(self, amount):
        """Повертає (списано, комісія); списано = сума + комісія."""
        if (not isinstance(amount, (int, float)) or isinstance(amount, bool)
                or not math.isfinite(amount) or amount <= 0):
            raise ValueError("сума має бути додатним числом")
        fee = self.fee(amount)
        return round(amount + fee, 2), round(fee, 2)


class Card(PaymentMethod):
    """Картка: комісія 1.5 %."""

    def fee(self, amount):
        return amount * 0.015


class PayPal(PaymentMethod):
    """PayPal: 3 % + 5 грн."""

    def fee(self, amount):
        return amount * 0.03 + 5


class Crypto(PaymentMethod):
    """Криптовалюта: комісія 0.5 %."""

    def fee(self, amount):
        return amount * 0.005


def cheapest(methods, amount):
    """Метод з найменшою комісією для суми (при рівності — перший у списку)."""
    if not methods:
        raise ValueError("список методів порожній")
    best = min(methods, key=lambda m: m.fee(amount))
    best.pay(amount)  # перевірка суми
    return best


if __name__ == "__main__":
    methods = [Card(), PayPal(), Crypto()]
    for m in methods:
        print(type(m).__name__, m.pay(1000))
    print("Найдешевший:", type(cheapest(methods, 1000)).__name__)


# ---------------------------- тести ----------------------------

def test_pay_each_method():
    assert Card().pay(1000) == (1015.0, 15.0)
    assert PayPal().pay(1000) == (1035.0, 35.0)
    assert Crypto().pay(1000) == (1005.0, 5.0)


def test_paypal_fixed_part_dominates_small_amounts():
    assert PayPal().pay(10) == (15.3, 5.3)


def test_cheapest():
    methods = [Card(), PayPal(), Crypto()]
    assert isinstance(cheapest(methods, 1000), Crypto)
    assert isinstance(cheapest([Card(), PayPal()], 1000), Card)
    only = PayPal()
    assert cheapest([only], 50) is only


def test_cheapest_tie_returns_first():
    a, b = Card(), Card()
    assert cheapest([a, b], 100) is a


def test_rounding_to_kopecks():
    assert Card().pay(0.01) == (0.01, 0.0)
    assert Card().pay(33.33) == (33.83, 0.5)


def test_isinstance():
    assert all(isinstance(m, PaymentMethod) for m in (Card(), PayPal(), Crypto()))


@pytest.mark.parametrize("amount", [0, -10, "100", None, True, float("nan")])
def test_invalid_amount(amount):
    for m in (Card(), PayPal(), Crypto()):
        with pytest.raises(ValueError):
            m.pay(amount)


def test_cheapest_invalid():
    with pytest.raises(ValueError):
        cheapest([], 100)
    with pytest.raises(ValueError):
        cheapest([Card()], -5)


def test_base_is_abstract():
    with pytest.raises(NotImplementedError):
        PaymentMethod().pay(10)
