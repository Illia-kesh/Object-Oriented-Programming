"""Shared validation helpers (DRY): every failure is a ValueError."""
import math


def require_text(value, name):
    """Return the stripped text or raise ValueError if it is blank."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")
    return value.strip()


def require_number(value, name):
    """Return the value if it is a finite number (bool is rejected)."""
    is_number = isinstance(value, (int, float))
    if isinstance(value, bool) or not is_number or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    return value


def require_positive(value, name):
    """Return the value if it is a number greater than zero."""
    require_number(value, name)
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value


def require_int(value, name):
    """Return the value if it is an int (bool is rejected)."""
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f"{name} must be an integer")
    return value


def require_positive_int(value, name):
    """Return the value if it is an integer greater than zero."""
    require_int(value, name)
    if value <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return value


def require_in_range(value, name, bounds):
    """Return the value if low <= value <= high (bounds = (low, high))."""
    low, high = bounds
    require_number(value, name)
    if not low <= value <= high:
        raise ValueError(f"{name} must be between {low} and {high}")
    return value
