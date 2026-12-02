"""Tests for task 8.1."""
import pytest

from task_8_1_car import Car
from task_8_1_engine import Engine

BAD_NUMBERS = [0, -5, "100", None, True]


def test_engine_standalone():
    engine = Engine(100)
    assert engine.power == 100
    assert not engine.is_running
    engine.start()
    assert engine.is_running
    engine.stop()
    assert not engine.is_running


def test_car_owns_and_hides_its_engine():
    car = Car("Toyota", 150)
    assert not hasattr(car, "engine")
    assert car.engine_power == 150
    assert not car.engine_running


def test_start_and_stop_delegate_to_the_engine():
    car = Car("Toyota", 150)
    car.start()
    assert car.engine_running
    car.stop()
    assert not car.engine_running


def test_drive_requires_a_running_engine():
    car = Car("Toyota", 150)
    with pytest.raises(RuntimeError):
        car.drive(10)
    car.start()
    car.drive(10)
    car.stop()
    with pytest.raises(RuntimeError):
        car.drive(5)
    assert car.mileage == 10


def test_mileage_accumulates_and_is_read_only():
    car = Car("Toyota", 150)
    car.start()
    car.drive(10)
    car.drive(2.5)
    assert car.mileage == 12.5
    with pytest.raises(AttributeError):
        car.mileage = 0


def test_cars_do_not_share_engines():
    first, second = Car("A", 100), Car("B", 100)
    first.start()
    assert first.engine_running
    assert not second.engine_running


@pytest.mark.parametrize("bad", BAD_NUMBERS)
def test_invalid_numbers(bad):
    with pytest.raises(ValueError):
        Engine(bad)
    with pytest.raises(ValueError):
        Car("Toyota", bad)
    car = Car("Toyota", 150)
    car.start()
    with pytest.raises(ValueError):
        car.drive(bad)


@pytest.mark.parametrize("brand", ["", "  ", None, 5])
def test_invalid_brand(brand):
    with pytest.raises(ValueError):
        Car(brand, 100)
