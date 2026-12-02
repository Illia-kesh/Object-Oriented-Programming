"""Task 8.7: the Transport interface and two implementations."""
import smtplib
from abc import ABC, abstractmethod
from email.message import EmailMessage

DEFAULT_SMTP_PORT = 25
MIN_PORT, MAX_PORT = 1, 65535
DEFAULT_SENDER = "noreply@example.com"
SUBJECT = "Notification"


def require_text(value, name):
    """Raise ValueError unless `value` is a non-empty string."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


class Transport(ABC):
    """Interface: anything that can deliver a message to a recipient."""

    @abstractmethod
    def send(self, recipient, message):
        """Deliver `message` to `recipient`."""


class SmtpTransport(Transport):
    """Delivers messages as e-mails through an SMTP server."""

    def __init__(self, host, port=DEFAULT_SMTP_PORT, sender=DEFAULT_SENDER):
        require_text(host, "host")
        require_text(sender, "sender")
        valid_port = isinstance(port, int) and not isinstance(port, bool)
        if not valid_port or not MIN_PORT <= port <= MAX_PORT:
            raise ValueError("port must be an integer from 1 to 65535")
        self._host, self._port, self._sender = host, port, sender

    def send(self, recipient, message):
        """Build an e-mail and hand it to the SMTP server."""
        email = EmailMessage()
        email["From"] = self._sender
        email["To"] = recipient
        email["Subject"] = SUBJECT
        email.set_content(message)
        with smtplib.SMTP(self._host, self._port) as server:
            server.send_message(email)


class FakeTransport(Transport):
    """Test double: remembers messages instead of sending them."""

    def __init__(self):
        self._sent = []

    @property
    def sent(self):
        """A snapshot of (recipient, message) pairs."""
        return tuple(self._sent)

    def send(self, recipient, message):
        """Remember the message."""
        self._sent.append((recipient, message))
