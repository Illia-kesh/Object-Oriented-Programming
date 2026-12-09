"""Task 10.10: a validated mapping built on MutableMapping."""
from collections.abc import MutableMapping


class Inventory(MutableMapping):
    """Maps sku -> quantity; quantities are non-negative integers.

    Only five methods are written by hand; get, pop, update, items,
    setdefault, `in` and `==` all come from MutableMapping.
    """

    def __init__(self, data=None):
        self._data = {}
        if data:
            self.update(data)

    def __getitem__(self, sku):
        return self._data[sku]

    def __setitem__(self, sku, quantity):
        valid = isinstance(quantity, int) and not isinstance(quantity, bool)
        if not valid or quantity < 0:
            raise ValueError("quantity must be a non-negative integer")
        self._data[sku] = quantity

    def __delitem__(self, sku):
        del self._data[sku]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)

    def total(self):
        """Total number of items in stock."""
        return sum(self._data.values())

    def __repr__(self):
        return f"Inventory({self._data!r})"
