"""Tests for task 3.2."""
import pytest

from task_3_2_temperature import Temperature


def test_fahrenheit_is_computed():
    assert Temperature(0).fahrenheit == 32
    assert Temperature(100).fahrenheit == 212
    assert Temperature(-40).fahrenheit == -40


def test_setting_fahrenheit_updates_celsius():
    temperature = Temperature()
    temperature.fahrenheit = 212
    assert temperature.celsius == pytest.approx(100)


def test_absolute_zero_is_the_limit():
    temperature = Temperature(-273.15)
    assert temperature.celsius == -273.15
    with pytest.raises(ValueError):
        temperature.celsius = -273.16
    assert temperature.celsius == -273.15


def test_fahrenheit_below_absolute_zero_is_rejected():
    temperature = Temperature(20)
    with pytest.raises(ValueError):
        temperature.fahrenheit = -500
    assert temperature.celsius == 20


@pytest.mark.parametrize("bad", ["hot", None, True, float("nan")])
def test_invalid_values(bad):
    with pytest.raises(ValueError):
        Temperature(bad)
    with pytest.raises(ValueError):
        Temperature().fahrenheit = bad
