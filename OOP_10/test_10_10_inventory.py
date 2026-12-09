"""Tests for task 10.10."""
import pytest

from task_10_10_inventory import Inventory


def test_basic_access_and_total():
    stock = Inventory({"a": 2, "b": 3})
    stock["c"] = 5
    assert stock["a"] == 2
    assert stock.total() == 10
    assert len(stock) == 3


def test_free_methods_from_mutable_mapping():
    stock = Inventory({"a": 2})
    assert stock.get("zzz", 0) == 0
    assert stock.pop("a") == 2
    stock.update({"x": 1, "y": 2})
    assert dict(stock.items()) == {"x": 1, "y": 2}
    assert "x" in stock
    assert stock.setdefault("z", 7) == 7


def test_equality_works_for_free():
    assert Inventory({"a": 1}) == Inventory({"a": 1})
    assert Inventory({"a": 1}) == {"a": 1}
    assert Inventory({"a": 1}) != Inventory({"a": 2})


@pytest.mark.parametrize("bad", [-1, 1.5, "3", None, True])
def test_invalid_quantities(bad):
    stock = Inventory()
    with pytest.raises(ValueError):
        stock["a"] = bad
    with pytest.raises(ValueError):
        Inventory({"a": bad})
    assert len(stock) == 0


def test_missing_key_and_delete():
    stock = Inventory({"a": 1})
    with pytest.raises(KeyError):
        stock["nope"]
    del stock["a"]
    assert len(stock) == 0
