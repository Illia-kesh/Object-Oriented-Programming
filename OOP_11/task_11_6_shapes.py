"""Task 11.6 (L): immutable shapes; Square is NOT a Rectangle."""
import math
from abc import ABC, abstractmethod
from dataclasses import dataclass

STRETCH_WIDTH, STRETCH_HEIGHT = 5, 4


def _positive(value, name):
    valid = isinstance(value, (int, float)) and not isinstance(value, bool)
    if not valid or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be a positive number")


class Shape(ABC):
    """Anything with an area. Every subtype is fully substitutable."""

    @abstractmethod
    def area(self):
        """Area of the shape."""


@dataclass(frozen=True)
class Rectangle(Shape):
    """An immutable rectangle."""

    width: float
    height: float

    def __post_init__(self):
        _positive(self.width, "width")
        _positive(self.height, "height")

    def area(self):
        return self.width * self.height

    def resized(self, width, height):
        """Return a new Rectangle with the given sides."""
        return Rectangle(width, height)


@dataclass(frozen=True)
class Square(Shape):
    """An immutable square: one side, no independent width/height."""

    side: float

    def __post_init__(self):
        _positive(self.side, "side")

    def area(self):
        return self.side * self.side


def stretch(rect):
    """Return `rect` resized to 5 x 4; only rectangles are accepted."""
    if not isinstance(rect, Rectangle):
        raise TypeError("stretch() works with rectangles only")
    return rect.resized(STRETCH_WIDTH, STRETCH_HEIGHT)


def total_area(shapes):
    """Works for ANY Shape, including Square."""
    return sum(shape.area() for shape in shapes)
