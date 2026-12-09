"""Task 12.8: ChatUser knows only its room, never other users."""
from validators import require_text


class ChatUser:
    """A participant that talks through a mediator (the room)."""

    def __init__(self, name):
        self._name = require_text(name, "name")
        self._room = None
        self._inbox = []

    @property
    def name(self):
        """User name (read-only)."""
        return self._name

    def say(self, text):
        """Send a message to the room (RuntimeError if not in one)."""
        text = require_text(text, "text")
        if self._room is None:
            raise RuntimeError(f"{self._name} is not in a chat room")
        self._room.broadcast(self, text)

    def receive(self, sender_name, text):
        """Called by the room to deliver a message."""
        self._inbox.append((sender_name, text))

    def inbox(self):
        """Received messages as an immutable tuple."""
        return tuple(self._inbox)

    def attach(self, room):
        """Called by the room when the user joins."""
        self._room = room

    def detach(self):
        """Called by the room when the user leaves."""
        self._room = None
