"""Task 10.2: an immutable, hashable value object."""
import math
from dataclasses import dataclass

CURRENCY_LENGTH = 3


def _check_amount(amount):
    """Raise ValueError unless amount is a finite non-negative number."""
    valid = (
        isinstance(amount, (int, float))
        and not isinstance(amount, bool)
        and math.isfinite(amount)
        and amount >= 0
    )
    if not valid:
        raise ValueError("amount must be a non-negative number")


def _check_currency(currency):
    """Raise ValueError unless currency is a 3-letter upper-case code."""
    valid = (
        isinstance(currency, str)
        and len(currency) == CURRENCY_LENGTH
        and currency.isalpha()
        and currency.isupper()
    )
    if not valid:
        raise ValueError("currency must be a 3-letter upper-case code")


@dataclass(frozen=True)
class Money:
    """An amount of money. Frozen, so it is hashable."""

    amount: float
    currency: str = "UAH"

    def __post_init__(self):
        _check_amount(self.amount)
        _check_currency(self.currency)

    def add(self, other):
        """Return a NEW Money; currencies must match."""
        if not isinstance(other, Money):
            raise TypeError("expected Money")
        if other.currency != self.currency:
            raise ValueError("cannot add different currencies")
        return Money(self.amount + other.amount, self.currency)


def main():
    """Show hashing and immutability."""
    total = Money(10).add(Money(5))
    print(total, {total: "ok"}, {Money(1), Money(1)})
    try:
        total.amount = 0
    except AttributeError as error:
        print(type(error).__name__)


if __name__ == "__main__":
    main()
