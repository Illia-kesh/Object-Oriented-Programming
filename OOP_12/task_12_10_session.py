"""Task 12.10: Session (seats and base price) and BookingError."""
from validators import require_positive, require_text


class BookingError(ValueError):
    """A seat is taken or does not exist."""


class Session:
    """GRASP Information Expert for seats.

    The session knows which seats exist and which are taken, so it
    decides whether a seat can be reserved.
    """

    def __init__(self, title, seats, base_price):
        self._title = require_text(title, "title")
        self._seats = frozenset(seats)
        if not self._seats:
            raise ValueError("a session needs at least one seat")
        self._base_price = require_positive(base_price, "base_price")
        self._taken = set()

    @property
    def title(self):
        """Film title (read-only)."""
        return self._title

    @property
    def base_price(self):
        """Base ticket price (read-only)."""
        return self._base_price

    def reserve(self, seat):
        """Mark a seat as taken or raise BookingError."""
        if seat not in self._seats:
            raise BookingError(f"seat {seat!r} does not exist")
        if seat in self._taken:
            raise BookingError(f"seat {seat!r} is already taken")
        self._taken.add(seat)
