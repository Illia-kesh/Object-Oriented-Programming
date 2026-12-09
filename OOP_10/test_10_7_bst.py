"""Tests for task 10.7."""
import pytest

from task_10_7_bst import BST


def build(values):
    tree = BST()
    for value in values:
        tree.insert(value)
    return tree


def test_in_order_traversal_is_sorted():
    tree = build([5, 3, 8, 1, 4, 9, 7])
    assert list(tree) == [1, 3, 4, 5, 7, 8, 9]


def test_membership_and_len():
    tree = build([5, 3, 8])
    assert 3 in tree and 8 in tree
    assert 4 not in tree
    assert len(tree) == 3


def test_duplicates_are_ignored():
    tree = build([2, 2, 2])
    assert len(tree) == 1
    assert list(tree) == [2]


def test_min_max():
    tree = build([5, 3, 8, 1])
    assert (tree.min(), tree.max()) == (1, 8)


def test_height():
    assert BST().height() == 0
    assert build([1]).height() == 1
    assert build([5, 3, 8]).height() == 2
    assert build([1, 2, 3, 4]).height() == 4


def test_empty_tree():
    tree = BST()
    assert len(tree) == 0 and 1 not in tree
    assert list(tree) == []
    with pytest.raises(ValueError):
        tree.min()
    with pytest.raises(ValueError):
        tree.max()


def test_traversal_is_a_generator():
    iterator = iter(build([2, 1, 3]))
    assert next(iterator) == 1
    assert next(iterator) == 2
