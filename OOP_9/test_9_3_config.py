"""Tests for task 9.3."""
import pytest

from task_9_3_config import ConfigError, load_port


def test_valid_ports():
    assert load_port({"port": "8080"}) == 8080
    assert load_port({"port": 1}) == 1


@pytest.mark.parametrize("config,cause", [
    ({}, KeyError), ({"port": "abc"}, ValueError),
    ({"port": None}, TypeError), (None, TypeError),
])
def test_cause_is_preserved(config, cause):
    with pytest.raises(ConfigError) as info:
        load_port(config)
    assert isinstance(info.value.__cause__, cause)


@pytest.mark.parametrize("port", [0, 70000, -5])
def test_out_of_range(port):
    with pytest.raises(ConfigError) as info:
        load_port({"port": port})
    assert info.value.__cause__ is None
