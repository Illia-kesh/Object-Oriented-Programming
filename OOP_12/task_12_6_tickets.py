"""Task 12.6: ticket types, one class per kind of customer."""
from abc import ABC, abstractmethod

CHILD_SHARE = 0.5   # a child pays 50% of the base price
SENIOR_SHARE = 0.7  # a senior pays 70% of the base price


class Ticket(ABC):
    """GRASP Polymorphism: each ticket type knows its own price."""

    @abstractmethod
    def price(self, base):
        """Price of this ticket for a given base price."""


class Adult(Ticket):
    """Pays the full base price."""

    def price(self, base):
        return base


class Child(Ticket):
    """Pays 50% of the base price."""

    def price(self, base):
        return base * CHILD_SHARE


class Senior(Ticket):
    """Pays 70% of the base price."""

    def price(self, base):
        return base * SENIOR_SHARE
