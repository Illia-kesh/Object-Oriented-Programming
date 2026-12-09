"""Task 12.4: Customer exposes only city_name()."""
from task_12_4_geo import Address
from validators import require_text


class Customer:
    """A customer who lives at an address."""

    def __init__(self, name, address):
        self._name = require_text(name, "name")
        if not isinstance(address, Address):
            raise ValueError("address must be an Address")
        self._address = address

    def city_name(self):
        """Delegate to the address, hiding Address and City."""
        return self._address.city_name()
