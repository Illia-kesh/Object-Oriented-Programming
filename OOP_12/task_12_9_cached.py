"""Task 12.9: CachedRates, a wrapper that counts source calls."""
from task_12_9_rates import RateProvider


class CachedRates(RateProvider):
    """Wraps another provider and asks it once per currency pair."""

    def __init__(self, source):
        if not isinstance(source, RateProvider):
            raise ValueError("source must be a RateProvider")
        self._source = source
        self._cache = {}
        self._source_calls = 0

    @property
    def source_calls(self):
        """How many times the real source was asked."""
        return self._source_calls

    def rate(self, source, target):
        pair = (source, target)
        if pair not in self._cache:
            self._cache[pair] = self._source.rate(source, target)
            self._source_calls += 1
        return self._cache[pair]
