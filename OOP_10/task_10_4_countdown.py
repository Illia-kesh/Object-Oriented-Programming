"""Task 10.4: a re-iterable collection (a fresh pass every time)."""


class Countdown:
    """Counts n, n-1, ..., 1; every `for` starts a new traversal."""

    def __init__(self, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("n must be a non-negative integer")
        self._n = n

    def __iter__(self):
        # A generator: each call returns an independent iterator.
        yield from range(self._n, 0, -1)

    def __len__(self):
        return self._n
