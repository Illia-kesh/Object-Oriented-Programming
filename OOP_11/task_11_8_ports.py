"""Task 11.8 (D): the abstractions plus simple implementations."""
from abc import ABC, abstractmethod


class OrderRepository(ABC):
    """Stores orders."""

    @abstractmethod
    def save(self, order):
        """Persist an order."""


class Notifier(ABC):
    """Sends notifications."""

    @abstractmethod
    def send(self, message):
        """Deliver a message."""


class InMemoryRepository(OrderRepository):
    """Keeps orders in a list (tests and demos)."""

    def __init__(self):
        self.orders = []

    def save(self, order):
        self.orders.append(order)


class FakeNotifier(Notifier):
    """Remembers messages instead of sending them."""

    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)
