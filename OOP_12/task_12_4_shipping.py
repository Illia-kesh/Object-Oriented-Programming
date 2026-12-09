"""Task 12.4: Shipping depends only on city_name()."""

DEFAULT_COST = 100
CITY_COSTS = {"Kyiv": 50, "Lviv": 80}


class Shipping:
    """GRASP Low Coupling.

    It calls only `customer.city_name()`. It does not know Address or
    City, so any object with that method works and the address model
    can change freely.
    """

    def cost(self, customer):
        """Delivery cost for the customer's city."""
        return CITY_COSTS.get(customer.city_name(), DEFAULT_COST)
