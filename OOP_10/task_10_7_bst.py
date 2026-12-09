"""Task 10.7: a binary search tree with a generator traversal."""


class _Node:
    """A tree node (internal helper)."""

    __slots__ = ("value", "left", "right")

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def _insert(node, value):
    """Insert recursively; returns (subtree root, was_added)."""
    if node is None:
        return _Node(value), True
    if value == node.value:
        return node, False
    side = "left" if value < node.value else "right"
    child, added = _insert(getattr(node, side), value)
    setattr(node, side, child)
    return node, added


def _height(node):
    """Number of levels below and including node."""
    if node is None:
        return 0
    return 1 + max(_height(node.left), _height(node.right))


def _walk(node):
    """In-order traversal (left, node, right) as a generator."""
    if node is None:
        return
    yield from _walk(node.left)
    yield node.value
    yield from _walk(node.right)


class BST:
    """Binary search tree of unique, mutually comparable values."""

    def __init__(self):
        self._root = None
        self._size = 0

    def insert(self, value):
        """Add a value; duplicates are ignored."""
        self._root, added = _insert(self._root, value)
        self._size += added

    def height(self):
        """Tree height (0 for an empty tree)."""
        return _height(self._root)

    def min(self):
        """Smallest value; ValueError if empty."""
        node = self._root
        if node is None:
            raise ValueError("the tree is empty")
        while node.left is not None:
            node = node.left
        return node.value

    def max(self):
        """Largest value; ValueError if empty."""
        node = self._root
        if node is None:
            raise ValueError("the tree is empty")
        while node.right is not None:
            node = node.right
        return node.value

    def __contains__(self, value):
        node = self._root
        while node is not None and node.value != value:
            node = node.left if value < node.value else node.right
        return node is not None

    def __len__(self):
        return self._size

    def __iter__(self):
        return _walk(self._root)
