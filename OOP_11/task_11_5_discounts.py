"""Task 11.5 (O): discount strategies; add new ones, never edit."""
from abc import ABC, abstractmethod

VIP_RATE = 0.20
STUDENT_RATE = 0.10


class Discount(ABC):
    """A pricing strategy."""

    @abstractmethod
    def apply(self, amount):
        """Return the amount to pay."""


class RateDiscount(Discount):
    """Takes a fixed fraction off the amount."""

    def __init__(self, rate):
        if not isinstance(rate, (int, float)) or not 0 <= rate <= 1:
            raise ValueError("rate must be between 0 and 1")
        self._rate = rate

    def apply(self, amount):
        return amount * (1 - self._rate)


class RegularDiscount(RateDiscount):
    """Regular customers pay the full price."""

    def __init__(self):
        super().__init__(0)


class VipDiscount(RateDiscount):
    """VIP customers get 20% off."""

    def __init__(self):
        super().__init__(VIP_RATE)


class StudentDiscount(RateDiscount):
    """Students get 10% off."""

    def __init__(self):
        super().__init__(STUDENT_RATE)
