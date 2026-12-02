"""Task 7.3: CountingStorage, a wrapper that counts operations."""
from collections import Counter

from task_7_3_storage import MemoryStorage, Storage, backup

SAVE, LOAD, DELETE, KEYS = "save", "load", "delete", "keys"


class CountingStorage(Storage):
    """Wrapper that counts every call made to another storage."""

    def __init__(self, inner):
        if not isinstance(inner, Storage):
            raise TypeError("inner must be a Storage")
        self._inner = inner
        self._counts = Counter()

    @property
    def total_operations(self):
        """Number of all calls so far, failed ones included."""
        return sum(self._counts.values())

    def count(self, operation):
        """Calls of one operation: 'save', 'load', 'delete' or 'keys'."""
        return self._counts[operation]

    def save(self, key, value):
        self._counts[SAVE] += 1
        self._inner.save(key, value)

    def load(self, key):
        self._counts[LOAD] += 1
        return self._inner.load(key)

    def delete(self, key):
        self._counts[DELETE] += 1
        self._inner.delete(key)

    def keys(self):
        self._counts[KEYS] += 1
        return self._inner.keys()


def main():
    """Back up one storage into another and report the operation counts."""
    source = CountingStorage(MemoryStorage())
    target = CountingStorage(MemoryStorage())
    source.save("a", 1)
    source.save("b", 2)
    copied = backup(source, target)
    print(f"copied {copied} keys")
    print(source.total_operations, target.total_operations)


if __name__ == "__main__":
    main()
