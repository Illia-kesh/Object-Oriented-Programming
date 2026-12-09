"""Task 10.3: a cart with a safe default_factory list."""
import math
from dataclasses import dataclass, field


@dataclass(frozen=True)
class CartItem:
    """One cart position."""

    name: str
    price: float
    qty: int


def _check_item(name, price, qty):
    """Raise ValueError for an invalid position."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name must be a non-empty string")
    price_ok = (
        isinstance(price, (int, float))
        and not isinstance(price, bool)
        and math.isfinite(price)
        and price >= 0
    )
    if not price_ok:
        raise ValueError("price must be a non-negative number")
    if not isinstance(qty, int) or isinstance(qty, bool) or qty <= 0:
        raise ValueError("qty must be a positive integer")


@dataclass
class Cart:
    """A shopping cart; each cart gets its OWN list."""

    items: list = field(default_factory=list)

    def add(self, name, price, qty=1):
        """Add a position to the cart."""
        _check_item(name, price, qty)
        self.items.append(CartItem(name, price, qty))

    def total(self):
        """Total price of all positions."""
        return sum(item.price * item.qty for item in self.items)


def main():
    """Two carts never share their lists."""
    first, second = Cart(), Cart()
    first.add("Pen", 2.5, 4)
    print(first.total(), second.total(), first.items is second.items)


if __name__ == "__main__":
    main()
