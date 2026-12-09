"""Task 3.6: Thermostat whose setter clamps instead of failing."""
from validators import require_number


class Thermostat:
    """Target temperature is limited to the range [min_t, max_t]."""

    def __init__(self, min_t, max_t, target=None):
        require_number(min_t, "min_t")
        require_number(max_t, "max_t")
        if min_t >= max_t:
            raise ValueError("min_t must be less than max_t")
        self._min_t = min_t
        self._max_t = max_t
        self.target = min_t if target is None else target

    @property
    def min_t(self):
        """Lowest allowed target (read-only)."""
        return self._min_t

    @property
    def max_t(self):
        """Highest allowed target (read-only)."""
        return self._max_t

    @property
    def target(self):
        """Target temperature, always inside the range."""
        return self._target

    @target.setter
    def target(self, value):
        require_number(value, "target")
        self._target = max(self._min_t, min(self._max_t, value))

    def heating_needed(self, current):
        """True when the current temperature is below the target."""
        require_number(current, "current")
        return current < self._target


def main():
    """Out-of-range targets are clamped."""
    thermostat = Thermostat(10, 30)
    thermostat.target = 99
    print(thermostat.target, thermostat.heating_needed(20))


if __name__ == "__main__":
    main()
