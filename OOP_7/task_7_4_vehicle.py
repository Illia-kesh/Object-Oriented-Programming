"""Task 7.4: Vehicle with an abstract max_speed property."""
import math
from abc import ABC, abstractmethod

CAR_SPEED_KMH = 180
BICYCLE_SPEED_KMH = 25
PLANE_SPEED_KMH = 900
DEMO_DISTANCE_KM = 900


class Vehicle(ABC):
    """Abstract vehicle: subclasses define their maximum speed in km/h."""

    @property
    @abstractmethod
    def max_speed(self):
        """Maximum speed in km/h."""

    def travel_time(self, km):
        """Hours needed to cover `km` at maximum speed."""
        valid = (
            isinstance(km, (int, float))
            and not isinstance(km, bool)
            and math.isfinite(km)
            and km >= 0
        )
        if not valid:
            raise ValueError("km must be a non-negative finite number")
        return km / self.max_speed


class Car(Vehicle):
    """Passenger car."""

    @property
    def max_speed(self):
        return CAR_SPEED_KMH


class Bicycle(Vehicle):
    """Bicycle."""

    @property
    def max_speed(self):
        return BICYCLE_SPEED_KMH


class Plane(Vehicle):
    """Passenger plane."""

    @property
    def max_speed(self):
        return PLANE_SPEED_KMH


def main():
    """Compare travel times of different vehicles."""
    for vehicle in (Car(), Bicycle(), Plane()):
        hours = vehicle.travel_time(DEMO_DISTANCE_KM)
        print(f"{type(vehicle).__name__}: {hours:.1f} h")


if __name__ == "__main__":
    main()
