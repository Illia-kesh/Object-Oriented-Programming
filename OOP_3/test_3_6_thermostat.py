"""Tests for task 3.6."""
import pytest

from task_3_6_thermostat import Thermostat


def test_target_is_clamped_to_the_range():
    thermostat = Thermostat(10, 30)
    thermostat.target = 99
    assert thermostat.target == 30
    thermostat.target = -5
    assert thermostat.target == 10
    thermostat.target = 22
    assert thermostat.target == 22


def test_boundaries_are_kept_as_is():
    thermostat = Thermostat(10, 30)
    thermostat.target = 10
    assert thermostat.target == 10
    thermostat.target = 30
    assert thermostat.target == 30


def test_heating_needed():
    thermostat = Thermostat(10, 30, target=22)
    assert thermostat.heating_needed(18)
    assert not thermostat.heating_needed(22)
    assert not thermostat.heating_needed(25)


def test_initial_target_is_clamped_too():
    assert Thermostat(10, 30, target=100).target == 30
    assert Thermostat(10, 30).target == 10


@pytest.mark.parametrize("low,high", [(30, 10), (5, 5), ("a", 5), (1, None)])
def test_invalid_range(low, high):
    with pytest.raises(ValueError):
        Thermostat(low, high)


def test_invalid_values_are_errors_not_clamped():
    thermostat = Thermostat(10, 30, target=20)
    with pytest.raises(ValueError):
        thermostat.target = "warm"
    with pytest.raises(ValueError):
        thermostat.heating_needed(None)
    assert thermostat.target == 20
