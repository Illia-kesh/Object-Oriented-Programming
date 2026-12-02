"""Task 7.7: Logger interface and three implementations."""
from abc import ABC, abstractmethod

INFO = "INFO"
ERROR = "ERROR"


class Logger(ABC):
    """Interface: anything that can record a message with a level."""

    @abstractmethod
    def log(self, level, msg):
        """Record `msg` with the given severity `level`."""


class ListLogger(Logger):
    """Keeps (level, message) pairs in a list, which is handy in tests."""

    def __init__(self):
        self._entries = []

    @property
    def entries(self):
        """Read-only snapshot of everything logged so far."""
        return tuple(self._entries)

    def log(self, level, msg):
        self._entries.append((level, msg))


class StreamLogger(Logger):
    """Writes lines like '[INFO] text' to any text stream."""

    def __init__(self, stream):
        self._stream = stream

    def log(self, level, msg):
        self._stream.write(f"[{level}] {msg}\n")


class NullLogger(Logger):
    """Discards everything, so callers never need `if logger:` checks."""

    def log(self, level, msg):
        """Intentionally does nothing."""
