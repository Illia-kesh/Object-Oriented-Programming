"""Task 8.6: a Stack built by delegation (HAS-A list, not IS-A list)."""


class Stack:
    """A LIFO stack.

    Relationship: composition by delegation. The stack contains a private
    list and forwards only the operations a stack needs. It does not
    inherit from list, so append, insert, sort and friends do not exist.
    """

    def __init__(self):
        self._items = []

    def push(self, item):
        """Put an item on top."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item."""
        if not self._items:
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it."""
        if not self._items:
            raise IndexError("peek at an empty stack")
        return self._items[-1]

    def size(self):
        """Number of items on the stack."""
        return len(self._items)

    def __len__(self):
        return len(self._items)


def main():
    """Push two items, then look at and remove the top one."""
    stack = Stack()
    stack.push(1)
    stack.push(2)
    print(stack.peek(), stack.pop(), stack.size())


if __name__ == "__main__":
    main()
