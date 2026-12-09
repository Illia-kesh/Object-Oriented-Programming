"""Task 10.4: a one-shot iterator (exhausted after one pass)."""


class Fibonacci:
    """Iterator over the first n Fibonacci numbers.

    It is its own iterator, so it can be used only once.
    """

    def __init__(self, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("n must be a non-negative integer")
        self._left = n
        self._current, self._next = 0, 1

    def __iter__(self):
        return self

    def __next__(self):
        if self._left == 0:
            raise StopIteration
        self._left -= 1
        value = self._current
        self._current, self._next = self._next, self._current + self._next
        return value
