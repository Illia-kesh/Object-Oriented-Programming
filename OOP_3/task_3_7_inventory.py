"""Task 3.7: Inventory with a hidden dictionary."""
from validators import require_positive_int, require_text


class Inventory:
    """A warehouse; the internal dict is never exposed."""

    def __init__(self):
        self._stock = {}

    def add(self, name, qty):
        """Add a positive whole number of items."""
        name = require_text(name, "name")
        require_positive_int(qty, "qty")
        self._stock[name] = self._stock.get(name, 0) + qty

    def remove(self, name, qty):
        """Remove items; never more than are in stock."""
        name = require_text(name, "name")
        require_positive_int(qty, "qty")
        if qty > self.quantity(name):
            raise ValueError(f"not enough {name!r} in stock")
        self._stock[name] -= qty
        if self._stock[name] == 0:
            del self._stock[name]

    def quantity(self, name):
        """How many items of this name are in stock (0 if none)."""
        return self._stock.get(name, 0)

    def items(self):
        """A COPY of the stock, so callers cannot change it."""
        return dict(self._stock)


def main():
    """Add, remove and list."""
    inventory = Inventory()
    inventory.add("apple", 5)
    inventory.remove("apple", 2)
    print(inventory.quantity("apple"), inventory.items())


if __name__ == "__main__":
    main()
