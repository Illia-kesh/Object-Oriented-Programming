"""Task 12.3: the TodoList model (no knowledge of any UI)."""
from validators import require_positive_int, require_text


class TodoList:
    """Pure domain model: stores tasks and their done flags."""

    def __init__(self):
        self._items = []  # each item is [text, done]

    def add(self, text):
        """Add a new, not yet done task and return its text."""
        text = require_text(text, "text")
        self._items.append([text, False])
        return text

    def mark_done(self, number):
        """Mark task N (counting from 1) as done; return its text."""
        require_positive_int(number, "number")
        if number > len(self._items):
            raise ValueError(f"there is no task {number}")
        self._items[number - 1][1] = True
        return self._items[number - 1][0]

    def items(self):
        """All tasks as an immutable tuple of (text, done) pairs."""
        return tuple((text, done) for text, done in self._items)
