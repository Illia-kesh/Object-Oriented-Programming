"""Task 3.2: Temperature with celsius and fahrenheit properties."""
from validators import require_number

ABSOLUTE_ZERO_C = -273.15
FREEZING_F = 32
RATIO = 9 / 5


class Temperature:
    """Stores celsius; fahrenheit is computed and can be assigned."""

    def __init__(self, celsius=0):
        self.celsius = celsius

    @property
    def celsius(self):
        """Temperature in degrees Celsius (not below absolute zero)."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        require_number(value, "celsius")
        if value < ABSOLUTE_ZERO_C:
            raise ValueError("below absolute zero (-273.15 C)")
        self._celsius = value

    @property
    def fahrenheit(self):
        """Temperature in degrees Fahrenheit (computed from celsius)."""
        return self._celsius * RATIO + FREEZING_F

    @fahrenheit.setter
    def fahrenheit(self, value):
        require_number(value, "fahrenheit")
        self.celsius = (value - FREEZING_F) / RATIO


def main():
    """Show both scales."""
    temperature = Temperature(100)
    print(temperature.fahrenheit)
    temperature.fahrenheit = 32
    print(temperature.celsius)


if __name__ == "__main__":
    main()
