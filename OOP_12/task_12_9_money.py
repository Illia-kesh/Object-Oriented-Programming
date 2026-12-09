"""Task 12.9: Money converts through any RateProvider."""
from dataclasses import dataclass

from task_12_9_rates import RateProvider
from validators import require_number, require_text


@dataclass(frozen=True)
class Money:
    """An immutable amount in a currency."""

    amount: float
    currency: str

    def __post_init__(self):
        require_number(self.amount, "amount")
        require_text(self.currency, "currency")

    def convert(self, to, provider):
        """Return Money in the `to` currency using the provider."""
        if not isinstance(provider, RateProvider):
            raise ValueError("provider must be a RateProvider")
        rate = provider.rate(self.currency, to)
        return Money(self.amount * rate, to)
