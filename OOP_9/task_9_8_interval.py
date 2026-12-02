"""Task 9.8: a class that protects its invariant."""
import math


class InvariantError(Exception):
    """An operation would break the class invariant."""


def _check_bounds(low, high):
    for value in (low, high):
        valid = isinstance(value, (int, float)) and not isinstance(
            value, bool)
        if not valid or not math.isfinite(value):
            raise InvariantError("bounds must be finite numbers")
    if low > high:
        raise InvariantError("low must not exceed high")


class Interval:
    """A numeric interval. Invariant: low <= high, always."""

    def __init__(self, low, high):
        _check_bounds(low, high)
        self._low, self._high = low, high

    @property
    def low(self):
        """Lower bound."""
        return self._low

    @property
    def high(self):
        """Upper bound."""
        return self._high

    def length(self):
        """Width of the interval."""
        return self._high - self._low

    def contains(self, value):
        """True if the value lies inside (bounds included)."""
        return self._low <= value <= self._high

    def set_low(self, low):
        """Change the lower bound without breaking the invariant."""
        _check_bounds(low, self._high)
        self._low = low

    def set_high(self, high):
        """Change the upper bound without breaking the invariant."""
        _check_bounds(self._low, high)
        self._high = high
