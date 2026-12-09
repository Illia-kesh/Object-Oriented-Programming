"""Tests for task 10.6."""
import pytest

from task_10_6_sorted_list import SortedList


def test_always_sorted():
    items = SortedList([5, 1, 3])
    items.add(4)
    items.add(0)
    assert list(items) == [0, 1, 3, 4, 5]


def test_contains_uses_exact_match():
    items = SortedList([1, 3, 5])
    assert 3 in items
    assert 4 not in items
    assert 0 not in items and 9 not in items


def test_remove():
    items = SortedList([1, 2, 2, 3])
    items.remove(2)
    assert list(items) == [1, 2, 3]
    with pytest.raises(ValueError):
        items.remove(99)


def test_len_getitem_repr():
    items = SortedList([3, 1])
    assert len(items) == 2
    assert items[0] == 1 and items[-1] == 3
    assert items[0:2] == [1, 3]
    assert repr(items) == "SortedList([1, 3])"


def test_empty_list():
    items = SortedList()
    assert len(items) == 0
    assert 1 not in items
    with pytest.raises(ValueError):
        items.remove(1)
    with pytest.raises(IndexError):
        items[0]


def test_strings_work_too():
    items = SortedList(["pear", "apple"])
    assert list(items) == ["apple", "pear"]
