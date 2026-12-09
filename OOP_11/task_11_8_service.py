"""Task 11.8 (D): OrderService depends on abstractions only."""
from dataclasses import dataclass

from task_11_8_ports import Notifier, OrderRepository


@dataclass(frozen=True)
class Order:
    """A minimal order."""

    order_id: int
    total: float


class OrderService:
    """Places orders; dependencies are injected, never created here."""

    def __init__(self, repository, notifier):
        if not isinstance(repository, OrderRepository):
            raise TypeError("repository must be an OrderRepository")
        if not isinstance(notifier, Notifier):
            raise TypeError("notifier must be a Notifier")
        self._repository = repository
        self._notifier = notifier

    def place(self, order):
        """Validate, save and announce an order."""
        if order.total <= 0:
            raise ValueError("order total must be positive")
        self._repository.save(order)
        self._notifier.send(f"Order {order.order_id} placed")
