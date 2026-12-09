"""Task 11.10 (I, D): small abstractions plus test doubles."""
from abc import ABC, abstractmethod


class UserRepository(ABC):
    """Stores users."""

    @abstractmethod
    def exists(self, email):
        """True if a user with this e-mail is stored."""

    @abstractmethod
    def save(self, user):
        """Persist the user."""


class Notifier(ABC):
    """Sends notifications."""

    @abstractmethod
    def send(self, recipient, message):
        """Deliver a message."""


class InMemoryUserRepository(UserRepository):
    """Keeps users in a dict keyed by e-mail."""

    def __init__(self):
        self.users = {}

    def exists(self, email):
        return email in self.users

    def save(self, user):
        self.users[user.email] = user


class FakeNotifier(Notifier):
    """Remembers messages instead of sending them."""

    def __init__(self):
        self.sent = []

    def send(self, recipient, message):
        self.sent.append((recipient, message))
