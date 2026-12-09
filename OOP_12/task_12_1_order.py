"""Task 12.1: Order sums its lines and applies the discount."""
from task_12_1_order_line import OrderLine
from validators import require_in_range

PERCENT = 100
MAX_DISCOUNT = 100


class Order:
    """GRASP Information Expert.

    The order owns its lines and its discount, so it alone computes the
    total. There is no external "calculator" and no getters for lines.
    """

    def __init__(self, discount_pct=0):
        bounds = (0, MAX_DISCOUNT)
        self._discount_pct = require_in_range(
            discount_pct, "discount_pct", bounds)
        self._lines = []

    def add_line(self, line):
        """Add an OrderLine to the order."""
        if not isinstance(line, OrderLine):
            raise ValueError("line must be an OrderLine")
        self._lines.append(line)

    def total(self):
        """Sum of the subtotals minus the percentage discount."""
        gross = sum(line.subtotal() for line in self._lines)
        return gross * (PERCENT - self._discount_pct) / PERCENT
