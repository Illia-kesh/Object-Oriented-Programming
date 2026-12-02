"""Tests for task 7.4."""
import pytest

from task_7_4_vehicle import Bicycle, Car, Plane, Vehicle


def test_abstract_class_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Vehicle()


def test_subclass_without_max_speed_stays_abstract():
    class Broken(Vehicle):
        pass

    with pytest.raises(TypeError):
        Broken()


def test_custom_subclass_works():
    class Rocket(Vehicle):
        @property
        def max_speed(self):
            return 100

    assert Rocket().travel_time(50) == 0.5


@pytest.mark.parametrize("vehicle, km, hours", [
    (Car(), 180, 1.0),
    (Bicycle(), 50, 2.0),
    (Plane(), 450, 0.5),
])
def test_travel_time(vehicle, km, hours):
    assert vehicle.travel_time(km) == pytest.approx(hours)


def test_zero_distance_takes_no_time():
    assert Car().travel_time(0) == 0


def test_max_speed_is_read_only():
    with pytest.raises(AttributeError):
        Car().max_speed = 1


def test_vehicles_share_the_interface():
    vehicles = [Car(), Bicycle(), Plane()]
    assert all(isinstance(v, Vehicle) for v in vehicles)
    assert sorted(v.max_speed for v in vehicles) == [25, 180, 900]


@pytest.mark.parametrize("bad", [-1, "10", None, True, float("nan")])
def test_invalid_distance(bad):
    with pytest.raises(ValueError):
        Car().travel_time(bad)
