"""Task 10.6: a collection that is always sorted."""
from bisect import bisect_left, insort


class SortedList:
    """A list that keeps its items sorted; lookups use binary search."""

    def __init__(self, items=()):
        self._items = sorted(items)

    def add(self, item):
        """Insert an item at its sorted position."""
        insort(self._items, item)

    def remove(self, item):
        """Remove one occurrence; ValueError if it is absent."""
        index = self._find(item)
        if index is None:
            raise ValueError(f"{item!r} is not in the list")
        del self._items[index]

    def _find(self, item):
        """Index of item found by binary search, or None."""
        index = bisect_left(self._items, item)
        in_range = index < len(self._items)
        return index if in_range and self._items[index] == item else None

    def __contains__(self, item):
        return self._find(item) is not None

    def __len__(self):
        return len(self._items)

    def __getitem__(self, index):
        return self._items[index]

    def __iter__(self):
        return iter(self._items)

    def __repr__(self):
        return f"SortedList({self._items!r})"
