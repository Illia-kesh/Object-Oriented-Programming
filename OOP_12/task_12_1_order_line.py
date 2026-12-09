"""Task 12.1: OrderLine computes its own subtotal."""
from task_12_1_product import Product
from validators import require_positive_int


class OrderLine:
    """GRASP Information Expert.

    The line holds both the product and the quantity, so it is the
    class with the information needed to compute its own subtotal.
    """

    def __init__(self, product, qty):
        if not isinstance(product, Product):
            raise ValueError("product must be a Product")
        self._product = product
        self._qty = require_positive_int(qty, "qty")

    def subtotal(self):
        """Price of this line (unit price times quantity)."""
        return self._product.price * self._qty
