"""Task 8.7: a Notifier that receives its transport (dependency injection)."""
from task_8_7_transports import FakeTransport, Transport, require_text


class Notifier:
    """Sends notifications through a transport it is GIVEN.

    Relationship: aggregation plus dependency injection. The notifier
    never creates its transport, so production code can pass an
    SmtpTransport and tests can pass a FakeTransport.
    """

    def __init__(self, transport):
        if not isinstance(transport, Transport):
            raise TypeError("transport must be a Transport")
        self._transport = transport

    def notify(self, recipient, text):
        """Send `text` to `recipient`."""
        require_text(recipient, "recipient")
        require_text(text, "text")
        self._transport.send(recipient, f"Notification: {text}")


def main():
    """Send a notification through a fake transport and show it."""
    transport = FakeTransport()
    Notifier(transport).notify("bob@example.com", "Your order has shipped")
    print(transport.sent)


if __name__ == "__main__":
    main()
