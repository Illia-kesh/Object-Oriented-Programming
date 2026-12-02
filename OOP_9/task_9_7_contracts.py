"""Task 9.7: design by contract with decorators."""
import functools
import math


class ContractError(Exception):
    """A precondition or postcondition was violated."""


def requires(condition, message):
    """Check `condition(*args, **kwargs)` before calling the function."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if not condition(*args, **kwargs):
                raise ContractError(f"precondition failed: {message}")
            return func(*args, **kwargs)
        return wrapper
    return decorator


def ensures(condition, message):
    """Check `condition(result)` after the function returns."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            if not condition(result):
                raise ContractError(f"postcondition failed: {message}")
            return result
        return wrapper
    return decorator


@requires(lambda n: isinstance(n, int) and n >= 0, "n must be >= 0")
@ensures(lambda r: r >= 0, "result must be non-negative")
def isqrt(n):
    """Integer square root."""
    return math.isqrt(n)
