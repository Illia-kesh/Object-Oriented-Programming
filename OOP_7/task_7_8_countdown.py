"""Task 7.8: Countdown built on collections.abc.Sequence."""
from collections.abc import Sequence


class Countdown(Sequence):
    """The sequence n, n-1, ..., 1.

    Only __len__ and __getitem__ are written by hand. Iteration, `in`,
    `index`, `count` and `reversed` come from the Sequence mixins.
    """

    def __init__(self, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("n must be a non-negative integer")
        self._n = n

    def __len__(self):
        return self._n

    def __getitem__(self, index):
        # range() already implements int, negative and slice indexing,
        # including the IndexError for out-of-range positions.
        positions = range(self._n)[index]
        if isinstance(index, slice):
            return [self._n - position for position in positions]
        return self._n - positions


def main():
    """Show the behaviour Countdown gets without any extra code."""
    countdown = Countdown(5)
    print(list(countdown), 3 in countdown)
    print(countdown.index(2), countdown.count(4))
    print(list(reversed(countdown)), countdown[1:3])


if __name__ == "__main__":
    main()
