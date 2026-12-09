"""Task 12.9: the RateProvider interface and fixed rates."""
from abc import ABC, abstractmethod

from validators import require_positive


class RateProvider(ABC):
    """GRASP Protected Variations: the stable interface that hides
    how rates are obtained, so changing the source cannot break clients.
    """

    @abstractmethod
    def rate(self, source, target):
        """Exchange rate: 1 unit of `source` in `target` currency."""


class FixedRates(RateProvider):
    """Rates taken from a dict {(source, target): rate}."""

    def __init__(self, rates):
        self._rates = {
            pair: require_positive(value, "rate")
            for pair, value in rates.items()
        }

    def rate(self, source, target):
        if source == target:
            return 1
        if (source, target) not in self._rates:
            raise ValueError(f"no rate for {source}->{target}")
        return self._rates[(source, target)]
