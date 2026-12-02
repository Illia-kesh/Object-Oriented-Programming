"""Task 7.1: abstract Shape with Rect and Circle implementations."""
import math
from abc import ABC, abstractmethod

DECIMALS = 2


def _require_positive(value, name):
    """Reject anything that is not a finite number greater than zero."""
    valid = (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        and value > 0
    )
    if not valid:
        raise ValueError(f"{name} must be a positive finite number")


class Shape(ABC):
    """Abstract shape: subclasses define area and perimeter."""

    @abstractmethod
    def area(self):
        """Return the surface area."""

    @abstractmethod
    def perimeter(self):
        """Return the length of the boundary."""

    def describe(self):
        """Shared text built only from the abstract methods."""
        name = type(self).__name__
        area = f"{self.area():.{DECIMALS}f}"
        perimeter = f"{self.perimeter():.{DECIMALS}f}"
        return f"{name}: area={area}, perimeter={perimeter}"


class Rect(Shape):
    """Rectangle with a width and a height."""

    def __init__(self, width, height):
        _require_positive(width, "width")
        _require_positive(height, "height")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    """Circle with a radius."""

    def __init__(self, radius):
        _require_positive(radius, "radius")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


def main():
    """Show that one piece of code works with every implementation."""
    for shape in (Rect(3, 4), Circle(1)):
        print(shape.describe())
    try:
        Shape()
    except TypeError as error:
        print(f"TypeError: {error}")


if __name__ == "__main__":
    main()
