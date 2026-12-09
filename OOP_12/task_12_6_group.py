"""Task 12.6: Group ticket, added without changing total()."""
from task_12_6_tickets import Ticket
from validators import require_positive_int

GROUP_SHARE = 0.9  # 10% discount for the whole group


class Group(Ticket):
    """A group of `size` people, 10% cheaper per person."""

    def __init__(self, size):
        self._size = require_positive_int(size, "size")

    def price(self, base):
        return self._size * base * GROUP_SHARE
