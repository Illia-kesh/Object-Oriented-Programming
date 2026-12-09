"""Task 12.5: Stats."""
from validators import require_number


def _clean(values):
    """Return a sorted list of numbers; ValueError if empty/invalid."""
    numbers = sorted(require_number(v, "value") for v in values)
    if not numbers:
        raise ValueError("values must not be empty")
    return numbers


class Stats:
    """High Cohesion: computes statistics of numbers."""

    @staticmethod
    def mean(values):
        """Arithmetic mean."""
        numbers = _clean(values)
        return sum(numbers) / len(numbers)

    @staticmethod
    def median(values):
        """Middle value (average of the two middle ones if even)."""
        numbers = _clean(values)
        middle = len(numbers) // 2
        if len(numbers) % 2:
            return numbers[middle]
        return (numbers[middle - 1] + numbers[middle]) / 2
