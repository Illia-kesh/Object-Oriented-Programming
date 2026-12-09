"""Task 12.1: Product, an immutable value object."""
from dataclasses import dataclass

from validators import require_number, require_text


@dataclass(frozen=True)
class Product:
    """A product with a name and a non-negative unit price."""

    name: str
    price: float

    def __post_init__(self):
        require_text(self.name, "name")
        require_number(self.price, "price")
        if self.price < 0:
            raise ValueError("price must not be negative")
