"""Tests for task 8.7."""
import smtplib

import pytest

from task_8_7_notifier import Notifier
from task_8_7_transports import FakeTransport, SmtpTransport, Transport


class FakeSmtpServer:
    """Stands in for smtplib.SMTP so no network is needed."""

    instances = []

    def __init__(self, host, port):
        self.host, self.port, self.messages = host, port, []
        FakeSmtpServer.instances.append(self)

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        return False

    def send_message(self, message):
        self.messages.append(message)


def test_message_reaches_the_fake_transport():
    transport = FakeTransport()
    Notifier(transport).notify("bob@example.com", "Hello")
    assert transport.sent == (("bob@example.com", "Notification: Hello"),)


def test_messages_keep_their_order():
    transport = FakeTransport()
    notifier = Notifier(transport)
    notifier.notify("a", "one")
    notifier.notify("b", "two")
    assert [recipient for recipient, _ in transport.sent] == ["a", "b"]


def test_nothing_is_sent_before_notify():
    assert FakeTransport().sent == ()


def test_notifier_accepts_any_transport():
    class CountingTransport(Transport):
        count = 0

        def send(self, recipient, message):
            self.count += 1

    transport = CountingTransport()
    Notifier(transport).notify("x", "y")
    assert transport.count == 1


def test_smtp_transport_builds_an_email(monkeypatch):
    monkeypatch.setattr(smtplib, "SMTP", FakeSmtpServer)
    transport = SmtpTransport("mail.test", 2525, "me@test")
    Notifier(transport).notify("bob@example.com", "hi")
    server = FakeSmtpServer.instances[0]
    message = server.messages[0]
    assert (server.host, server.port) == ("mail.test", 2525)
    assert (message["To"], message["From"]) == ("bob@example.com", "me@test")
    assert message.get_content().strip() == "Notification: hi"


def test_transport_is_an_interface():
    with pytest.raises(TypeError):
        Transport()


def test_invalid_input():
    notifier = Notifier(FakeTransport())
    with pytest.raises(TypeError):
        Notifier("not a transport")
    with pytest.raises(ValueError):
        notifier.notify("", "text")
    with pytest.raises(ValueError):
        notifier.notify("a", "")
    with pytest.raises(ValueError):
        SmtpTransport("")
    with pytest.raises(ValueError):
        SmtpTransport("host", port=0)
