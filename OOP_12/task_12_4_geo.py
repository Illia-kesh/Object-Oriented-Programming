"""Task 12.4: City and Address with a delegating method."""
from validators import require_text


class City:
    """A city with a name."""

    def __init__(self, name):
        self.name = require_text(name, "name")


class Address:
    """A street address in a city."""

    def __init__(self, street, city):
        self._street = require_text(street, "street")
        if not isinstance(city, City):
            raise ValueError("city must be a City")
        self._city = city

    def city_name(self):
        """Delegate: callers never need to see the City object."""
        return self._city.name
