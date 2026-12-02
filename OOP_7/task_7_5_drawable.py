"""Task 7.5: structural typing with a runtime-checkable Protocol."""
from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    """Anything that has a draw() method returning a string."""

    def draw(self) -> str:
        """Return a text picture of the object."""


class Circle:
    """Does NOT inherit Drawable; it simply has a draw() method."""

    def __init__(self, radius):
        if not isinstance(radius, (int, float)) or radius <= 0:
            raise ValueError("radius must be a positive number")
        self.radius = radius

    def draw(self):
        return f"Circle(r={self.radius})"


class Label:
    """Does NOT inherit Drawable either."""

    def __init__(self, text):
        if not isinstance(text, str) or not text.strip():
            raise ValueError("text must be a non-empty string")
        self.text = text

    def draw(self):
        return f"Label: {self.text}"


class Rock:
    """Has no draw() method, so it does not satisfy the protocol."""


def render_all(items):
    """Draw only the items that satisfy the Drawable protocol."""
    return [item.draw() for item in items if isinstance(item, Drawable)]


def main():
    """Draw a mixed list; the Rock is skipped silently."""
    items = [Circle(2), Label("Hello"), Rock()]
    for picture in render_all(items):
        print(picture)


if __name__ == "__main__":
    main()
