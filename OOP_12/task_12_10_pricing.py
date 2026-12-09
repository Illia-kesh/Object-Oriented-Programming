"""Task 12.10: price rules (Polymorphism)."""
from abc import ABC, abstractmethod

VIP_MULTIPLIER = 1.5


class PriceRule(ABC):
    """GRASP Polymorphism: each rule decides the final price."""

    @abstractmethod
    def price(self, base_price):
        """Final ticket price for a base price."""


class Standard(PriceRule):
    """Base price."""

    def price(self, base_price):
        return base_price


class Vip(PriceRule):
    """Base price plus 50%."""

    def price(self, base_price):
        return base_price * VIP_MULTIPLIER
