"""Task 9.7: a stack whose pop() has a contract."""
from task_9_7_contracts import requires


class Stack:
    """LIFO stack; pop() requires a non-empty stack."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Put an item on top."""
        self._items.append(item)

    def size(self):
        """Number of items."""
        return len(self._items)

    @requires(lambda self: self.size() > 0, "stack must not be empty")
    def pop(self):
        """Remove and return the top item."""
        return self._items.pop()
