"""Task 8.1: a Car HAS an Engine (composition)."""
from task_8_1_engine import Engine, require_positive


class Car:
    """A car that HAS an engine.

    Relationship: composition. The car creates its own Engine and never
    hands it out, so outside code cannot corrupt the engine's state.
    """

    def __init__(self, brand, engine_power):
        if not isinstance(brand, str) or not brand.strip():
            raise ValueError("brand must be a non-empty string")
        self.brand = brand
        self._engine = Engine(engine_power)  # created by the whole
        self._mileage = 0

    @property
    def mileage(self):
        """Total distance driven (read-only)."""
        return self._mileage

    @property
    def engine_power(self):
        """Power of the inner engine."""
        return self._engine.power

    @property
    def engine_running(self):
        """Whether the inner engine is on."""
        return self._engine.is_running

    def start(self):
        """Delegate to the engine."""
        self._engine.start()

    def stop(self):
        """Delegate to the engine."""
        self._engine.stop()

    def drive(self, km):
        """Drive `km` kilometres; only allowed while the engine runs."""
        require_positive(km, "km")
        if not self._engine.is_running:
            raise RuntimeError("cannot drive: the engine is not running")
        self._mileage += km


def main():
    """Start the car, drive, and show the mileage."""
    car = Car("Toyota", 150)
    car.start()
    car.drive(25)
    print(car.brand, car.mileage, car.engine_running)


if __name__ == "__main__":
    main()
