"""Task 12.7: Invoice, a pure domain object."""
from dataclasses import dataclass

from validators import require_number, require_text


@dataclass(frozen=True)
class Invoice:
    """A number and an amount. It cannot save itself."""

    number: str
    amount: float

    def __post_init__(self):
        require_text(self.number, "number")
        require_number(self.amount, "amount")
        if self.amount < 0:
            raise ValueError("amount must not be negative")
