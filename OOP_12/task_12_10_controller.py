"""Task 12.10: BookingController and the responsibility table."""
from task_12_10_booking import Booking
from task_12_10_session import BookingError

# Responsibility table (responsibility -> class -> GRASP principle)
# -----------------------------------------------------------------
# know seats, which are taken    -> Session           -> Information Expert
# decide the final ticket price  -> PriceRule         -> Polymorphism
#   (Standard, Vip)
# record one booked seat         -> Booking           -> Information Expert
# store and total the bookings   -> BookingRepository -> Pure Fabrication
# take a request, reply with a   -> BookingController -> Controller
#   dict, turn errors into text
# keep Session independent of    -> Repository/Rule   -> Low Coupling,
#   storage and pricing                                  High Cohesion


class BookingController:
    """GRASP Controller: the entry point for "book a seat" requests."""

    def __init__(self, session, rule, repository):
        self._session = session
        self._rule = rule
        self._repository = repository

    def book(self, seat):
        """Book a seat; reply with {"ok": True/False, ...}."""
        try:
            self._session.reserve(seat)
        except BookingError as error:
            return {"ok": False, "error": str(error)}
        price = self._rule.price(self._session.base_price)
        booking = Booking(self._session.title, seat, price)
        self._repository.save(booking)
        return {"ok": True, "seat": seat, "price": price}
