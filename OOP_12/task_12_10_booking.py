"""Task 12.10: Booking and BookingRepository."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Booking:
    """An immutable record of one booked seat."""

    session_title: str
    seat: str
    price: float


class BookingRepository:
    """GRASP Pure Fabrication: keeps bookings so that Session and
    Booking do not need to know how or where they are stored.
    """

    def __init__(self):
        self._bookings = []

    def save(self, booking):
        """Store a booking."""
        self._bookings.append(booking)

    def all(self):
        """All bookings as an immutable tuple."""
        return tuple(self._bookings)

    def revenue(self):
        """Sum of all booking prices."""
        return sum(booking.price for booking in self._bookings)
