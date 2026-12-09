"""Task 3.5: Rectangle with positive sides and computed values."""
from validators import require_positive


class Rectangle:
    """A rectangle; sides must stay positive."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def width(self):
        """Width (positive)."""
        return self._width

    @width.setter
    def width(self, value):
        self._width = require_positive(value, "width")

    @property
    def height(self):
        """Height (positive)."""
        return self._height

    @height.setter
    def height(self, value):
        self._height = require_positive(value, "height")

    @property
    def area(self):
        """Area (computed, read-only)."""
        return self._width * self._height

    @property
    def perimeter(self):
        """Perimeter (computed, read-only)."""
        return 2 * (self._width + self._height)


def main():
    """Print area and perimeter."""
    rectangle = Rectangle(3, 4)
    print(rectangle.area, rectangle.perimeter)


if __name__ == "__main__":
    main()
