"""Task 9.4: retry a flaky call a limited number of times."""
import time
from dataclasses import dataclass


class RetryError(Exception):
    """All attempts failed; the last error is chained as the cause."""


@dataclass(frozen=True)
class RetryPolicy:
    """How many times to try, how long to wait, what to retry on."""

    attempts: int = 3
    delay: float = 0
    errors: tuple = (Exception,)

    def __post_init__(self):
        valid = isinstance(self.attempts, int) and self.attempts >= 1
        if not valid:
            raise ValueError("attempts must be a positive integer")
        if self.delay < 0:
            raise ValueError("delay must not be negative")


def retry(func, policy=RetryPolicy()):
    """Call func() until it succeeds or the policy's attempts run out.

    Only exceptions listed in policy.errors are retried; others
    propagate immediately.
    """
    last_error = None
    for attempt in range(policy.attempts):
        try:
            return func()
        except policy.errors as error:
            last_error = error
            if attempt < policy.attempts - 1:
                time.sleep(policy.delay)
    raise RetryError(
        f"failed after {policy.attempts} attempts") from last_error
