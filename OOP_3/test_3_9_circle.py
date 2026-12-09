"""Tests for task 3.9."""
import math

import pytest

from task_3_9_circle import Circle


def test_area_value():
    assert Circle(2).area == pytest.approx(math.pi * 4)


def test_area_is_computed_lazily_and_once():
    circle = Circle(2)
    assert circle.compute_count == 0
    circle.area
    circle.area
    circle.area
    assert circle.compute_count == 1


def test_cache_is_invalidated_by_a_new_radius():
    circle = Circle(1)
    circle.area
    circle.radius = 2
    assert circle.area == pytest.approx(math.pi * 4)
    assert circle.compute_count == 2


def test_setting_the_same_radius_keeps_the_cache():
    circle = Circle(3)
    circle.area
    circle.radius = 3
    circle.area
    assert circle.compute_count == 1


@pytest.mark.parametrize("bad", [0, -1, "2", None, True])
def test_invalid_radius(bad):
    with pytest.raises(ValueError):
        Circle(bad)


def test_failed_change_keeps_state_and_cache():
    circle = Circle(2)
    circle.area
    with pytest.raises(ValueError):
        circle.radius = -1
    circle.area
    assert circle.radius == 2
    assert circle.compute_count == 1


def test_compute_count_is_read_only():
    with pytest.raises(AttributeError):
        Circle(1).compute_count = 10
