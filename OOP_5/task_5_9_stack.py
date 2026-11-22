"""Задача 5.9 — Stack, LimitedStack, CountingStack."""
import pytest


class StackOverflowError(Exception):
    """Спроба додати елемент у заповнений стек."""


class Stack:
    """Стек (LIFO)."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("стек порожній")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("стек порожній")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)


class LimitedStack(Stack):
    """Стек з обмеженим розміром: при переповненні кидає StackOverflowError."""

    def __init__(self, max_size):
        super().__init__()
        if not isinstance(max_size, int) or isinstance(max_size, bool) or max_size <= 0:
            raise ValueError("max_size має бути додатним цілим")
        self.max_size = max_size

    def push(self, item):
        if len(self) >= self.max_size:
            raise StackOverflowError(f"стек заповнений (max_size={self.max_size})")
        super().push(item)


class CountingStack(Stack):
    """Стек, що рахує кількість викликів push."""

    def __init__(self):
        super().__init__()
        self.push_count = 0

    def push(self, item):
        self.push_count += 1
        super().push(item)


# ---------------------------- тести ----------------------------

def test_stack_basics():
    s = Stack()
    assert s.is_empty()
    s.push(1)
    s.push(2)
    assert (len(s), s.peek(), s.pop(), s.pop()) == (2, 2, 2, 1)
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()


def test_limited_stack_overflow():
    s = LimitedStack(2)
    s.push("a")
    s.push("b")  # рівно на межі — ще можна
    with pytest.raises(StackOverflowError):
        s.push("c")
    assert len(s) == 2
    s.pop()
    s.push("c")  # після pop місце знову є
    assert s.peek() == "c"


def test_counting_stack():
    s = CountingStack()
    assert s.push_count == 0
    s.push(1)
    s.push(2)
    s.pop()
    s.push(3)
    assert s.push_count == 3  # pop не рахується
    assert len(s) == 2  # логіка предка працює


def test_isinstance():
    ls, cs = LimitedStack(1), CountingStack()
    assert isinstance(ls, Stack) and isinstance(cs, Stack)
    assert not isinstance(ls, CountingStack)
    assert not isinstance(cs, LimitedStack)


@pytest.mark.parametrize("size", [0, -1, 1.5, "3", None, True])
def test_invalid_max_size(size):
    with pytest.raises(ValueError):
        LimitedStack(size)
