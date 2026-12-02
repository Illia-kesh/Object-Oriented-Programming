"""Task 8.1: the Engine part of a Car (composition)."""


def require_positive(value, name):
    """Raise ValueError unless `value` is a positive number."""
    is_number = isinstance(value, (int, float))
    if isinstance(value, bool) or not is_number or value <= 0:
        raise ValueError(f"{name} must be a positive number")


class Engine:
    """Engine with a power rating and a running state.

    Relationship: part of a Car (composition); it is never shared.
    """

    def __init__(self, power):
        require_positive(power, "power")
        self._power = power
        self._running = False

    @property
    def power(self):
        """Power rating (read-only)."""
        return self._power

    @property
    def is_running(self):
        """True while the engine is on."""
        return self._running

    def start(self):
        """Turn the engine on."""
        self._running = True

    def stop(self):
        """Turn the engine off."""
        self._running = False
