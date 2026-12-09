"""Task 11.5 (O): the Pricer replaces the if/elif chain."""
from task_11_5_discounts import (
    Discount, RegularDiscount, StudentDiscount, VipDiscount,
)


class Pricer:
    """Looks up the discount for a customer kind and applies it."""

    def __init__(self):
        self._discounts = {}

    def register(self, kind, discount):
        """Add support for a new customer kind."""
        if not isinstance(discount, Discount):
            raise TypeError("expected a Discount")
        self._discounts[kind] = discount

    def price(self, kind, amount):
        """Price for the customer kind; ValueError if unknown."""
        if amount < 0:
            raise ValueError("amount must not be negative")
        if kind not in self._discounts:
            raise ValueError(f"unknown customer kind: {kind!r}")
        return self._discounts[kind].apply(amount)


def default_pricer():
    """A Pricer that knows regular, vip and student customers."""
    pricer = Pricer()
    pricer.register("regular", RegularDiscount())
    pricer.register("vip", VipDiscount())
    pricer.register("student", StudentDiscount())
    return pricer
