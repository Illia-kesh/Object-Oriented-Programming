"""Task 8.5: an Order owns its OrderLine objects (composition)."""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """A product with a name and a unit price. Immutable value object."""

    name: str
    price: float

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("name must be a non-empty string")
        valid = (
            isinstance(self.price, (int, float))
            and not isinstance(self.price, bool)
            and math.isfinite(self.price)
            and self.price >= 0
        )
        if not valid:
            raise ValueError("price must be a non-negative number")


@dataclass(frozen=True)
class OrderLine:
    """One order line. Immutable; only Order creates lines."""

    product: Product
    qty: int

    def subtotal(self):
        """Price of this line."""
        return self.product.price * self.qty


def _require_quantity(qty):
    """Raise ValueError unless `qty` is a positive integer."""
    if not isinstance(qty, int) or isinstance(qty, bool) or qty <= 0:
        raise ValueError("qty must be a positive integer")


class Order:
    """An order made of lines.

    Relationship: composition. The order creates and owns every
    OrderLine; lines() hands out an immutable tuple of immutable lines,
    so outside code cannot change the order's inner state.
    """

    def __init__(self):
        self._lines = []

    def add(self, product, qty=1):
        """Add a product; the same product is merged into one line."""
        if not isinstance(product, Product):
            raise TypeError("expected a Product")
        _require_quantity(qty)
        for index, line in enumerate(self._lines):
            if line.product == product:
                self._lines[index] = OrderLine(product, line.qty + qty)
                return
        self._lines.append(OrderLine(product, qty))

    def total(self):
        """Total price of the order."""
        return sum(line.subtotal() for line in self._lines)

    def lines(self):
        """The order lines as a read-only tuple."""
        return tuple(self._lines)


def main():
    """Add the same product twice and print the merged result."""
    order = Order()
    order.add(Product("Pen", 2.5), 4)
    order.add(Product("Pen", 2.5), 2)
    order.add(Product("Notebook", 10))
    print(order.lines())
    print(order.total())


if __name__ == "__main__":
    main()
