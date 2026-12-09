"""Tests for task 3.7."""
import pytest

from task_3_7_inventory import Inventory


def test_add_and_remove():
    inventory = Inventory()
    inventory.add("apple", 5)
    inventory.add("apple", 3)
    inventory.remove("apple", 6)
    assert inventory.quantity("apple") == 2


def test_cannot_remove_more_than_available():
    inventory = Inventory()
    inventory.add("apple", 2)
    with pytest.raises(ValueError):
        inventory.remove("apple", 3)
    with pytest.raises(ValueError):
        inventory.remove("pear", 1)
    assert inventory.quantity("apple") == 2


def test_empty_items_disappear():
    inventory = Inventory()
    inventory.add("apple", 2)
    inventory.remove("apple", 2)
    assert inventory.items() == {}
    assert inventory.quantity("apple") == 0


def test_items_returns_a_copy():
    inventory = Inventory()
    inventory.add("apple", 2)
    snapshot = inventory.items()
    snapshot["apple"] = 999
    snapshot["hack"] = 1
    assert inventory.items() == {"apple": 2}


def test_the_dictionary_is_not_reachable():
    inventory = Inventory()
    assert not hasattr(inventory, "stock")
    assert not hasattr(inventory, "items_dict")


@pytest.mark.parametrize("qty", [0, -1, 1.5, "2", None, True])
def test_invalid_quantity(qty):
    inventory = Inventory()
    with pytest.raises(ValueError):
        inventory.add("apple", qty)
    with pytest.raises(ValueError):
        inventory.remove("apple", qty)


def test_invalid_name():
    with pytest.raises(ValueError):
        Inventory().add("  ", 1)
