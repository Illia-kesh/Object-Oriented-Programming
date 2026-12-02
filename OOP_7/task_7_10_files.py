"""Task 7.10: two small interfaces combined in one class."""
from abc import ABC, abstractmethod


def _require_text(value):
    """Files hold text only; anything else is a programming error."""
    if not isinstance(value, str):
        raise TypeError("text must be a string")


class Readable(ABC):
    """Interface: can return its text content."""

    @abstractmethod
    def read(self):
        """Return the whole content as a string."""


class Writable(ABC):
    """Interface: can accept text."""

    @abstractmethod
    def write(self, text):
        """Append `text` to the content."""


class MemoryFile(Readable, Writable):
    """In-memory file that is both readable and writable."""

    def __init__(self, content=""):
        _require_text(content)
        self._content = content

    def read(self):
        return self._content

    def write(self, text):
        _require_text(text)
        self._content += text


class ReadOnlyFile(Readable):
    """Fixed content that can only be read."""

    def __init__(self, content):
        _require_text(content)
        self._content = content

    def read(self):
        return self._content


def copy(src, dst):
    """Copy text from a Readable to a Writable, checking both types first."""
    if not isinstance(src, Readable):
        raise TypeError("src must be Readable")
    if not isinstance(dst, Writable):
        raise TypeError("dst must be Writable")
    dst.write(src.read())


def main():
    """Copy between different implementations, then show a rejection."""
    source = ReadOnlyFile("hello")
    target = MemoryFile()
    copy(source, target)
    print(target.read())
    try:
        copy(target, source)
    except TypeError as error:
        print(f"TypeError: {error}")


if __name__ == "__main__":
    main()
