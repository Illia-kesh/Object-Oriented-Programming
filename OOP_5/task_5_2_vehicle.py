"""Задача 5.2 — Vehicle, Car, Bike, Truck."""
import math

import pytest


def _is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


class Vehicle:
    """Транспортний засіб: марка та швидкість."""

    def __init__(self, brand, speed):
        if not isinstance(brand, str) or not brand.strip():
            raise ValueError("марка має бути непорожнім рядком")
        if not _is_number(speed) or speed < 0:
            raise ValueError("швидкість має бути невід'ємним числом")
        self.brand = brand
        self.speed = speed

    def wheels(self):
        return 0

    def describe(self):
        return f"{self.brand}, {self.speed} км/год, коліс: {self.wheels()}"


class Car(Vehicle):
    """Легковий автомобіль (4 колеса)."""

    def wheels(self):
        return 4

    def describe(self):
        return "Автомобіль " + super().describe()


class Bike(Vehicle):
    """Велосипед (2 колеса)."""

    def wheels(self):
        return 2

    def describe(self):
        return "Велосипед " + super().describe()


class Truck(Vehicle):
    """Вантажівка (6 коліс) із вантажопідйомністю в тоннах."""

    def __init__(self, brand, speed, capacity):
        super().__init__(brand, speed)
        if not _is_number(capacity) or capacity <= 0:
            raise ValueError("вантажопідйомність має бути додатним числом")
        self.capacity = capacity

    def wheels(self):
        return 6

    def describe(self):
        return "Вантажівка " + super().describe() + f", вантажопідйомність: {self.capacity} т"


# ---------------------------- тести ----------------------------

def test_wheels():
    assert Car("Toyota", 180).wheels() == 4
    assert Bike("BMX", 30).wheels() == 2
    assert Truck("MAN", 90, 20).wheels() == 6
    assert Vehicle("X", 0).wheels() == 0


def test_describe_extends_parent():
    assert Car("Toyota", 180).describe() == "Автомобіль Toyota, 180 км/год, коліс: 4"
    assert Bike("BMX", 30).describe() == "Велосипед BMX, 30 км/год, коліс: 2"
    assert Truck("MAN", 90, 20).describe() == (
        "Вантажівка MAN, 90 км/год, коліс: 6, вантажопідйомність: 20 т"
    )


def test_isinstance_and_attributes():
    t = Truck("MAN", 90, 20)
    assert isinstance(t, Truck) and isinstance(t, Vehicle)
    assert not isinstance(t, Car)
    assert (t.brand, t.speed, t.capacity) == ("MAN", 90, 20)  # частина предка ініціалізована


def test_zero_speed_is_ok():
    assert Car("Parked", 0).speed == 0


@pytest.mark.parametrize("args", [("", 10), ("A", -1), ("A", "fast"), (None, 10), ("A", True)])
def test_invalid_vehicle(args):
    with pytest.raises(ValueError):
        Car(*args)


@pytest.mark.parametrize("capacity", [0, -5, "20", None])
def test_invalid_capacity(capacity):
    with pytest.raises(ValueError):
        Truck("MAN", 90, capacity)
