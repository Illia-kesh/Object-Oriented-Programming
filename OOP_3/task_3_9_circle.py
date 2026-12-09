"""Task 3.9: Circle with a cached area."""
import math

from validators import require_positive


class Circle:
    """The area is recomputed only after the radius really changes."""

    def __init__(self, radius):
        self._compute_count = 0
        self._area = None
        self._radius = None
        self.radius = radius

    @property
    def radius(self):
        """Radius (positive)."""
        return self._radius

    @radius.setter
    def radius(self, value):
        require_positive(value, "radius")
        if value == self._radius:
            return  # nothing changed, the cache stays valid
        self._radius = value
        self._area = None  # invalidate the cache

    @property
    def area(self):
        """Area, cached until the radius changes."""
        if self._area is None:
            self._area = math.pi * self._radius ** 2
            self._compute_count += 1
        return self._area

    @property
    def compute_count(self):
        """How many times the area was actually computed."""
        return self._compute_count


def main():
    """Repeated reads do not recompute."""
    circle = Circle(2)
    _ = circle.area
    _ = circle.area
    print(circle.compute_count)
    circle.radius = 3
    _ = circle.area
    print(circle.compute_count)


if __name__ == "__main__":
    main()
