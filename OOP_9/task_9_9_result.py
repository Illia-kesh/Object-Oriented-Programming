"""Task 9.9: a Result type instead of exceptions."""
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Ok:
    """A successful result."""

    value: Any
    ok = True


@dataclass(frozen=True)
class Err:
    """A failed result with an error message."""

    error: str
    ok = False


def unwrap_or(result, default):
    """The value of an Ok, or `default` for an Err."""
    return result.value if result.ok else default


def safe_div(a, b):
    """Divide a by b; division by zero becomes Err."""
    if b == 0:
        return Err("division by zero")
    return Ok(a / b)


def parse_int(text):
    """Parse an int; bad input becomes Err instead of raising."""
    try:
        return Ok(int(text))
    except (TypeError, ValueError):
        return Err(f"not an integer: {text!r}")
