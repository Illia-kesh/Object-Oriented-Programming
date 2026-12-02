"""Task 8.2: immutable computer parts."""
import math
from dataclasses import dataclass


def _require_text(value, name):
    """Raise ValueError unless `value` is a non-empty string."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


@dataclass(frozen=True)
class Part:
    """A computer part: name, characteristic and price. Immutable."""

    name: str
    characteristic: str
    price: float
    kind = "Part"  # plain class attribute, so not a dataclass field

    def __post_init__(self):
        _require_text(self.name, "name")
        _require_text(self.characteristic, "characteristic")
        valid = (
            isinstance(self.price, (int, float))
            and not isinstance(self.price, bool)
            and math.isfinite(self.price)
            and self.price >= 0
        )
        if not valid:
            raise ValueError("price must be a non-negative number")


class CPU(Part):
    """Processor."""

    kind = "CPU"


class RAM(Part):
    """Memory module."""

    kind = "RAM"


class Disk(Part):
    """Storage drive."""

    kind = "Disk"
