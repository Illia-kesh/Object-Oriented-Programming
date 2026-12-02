"""Tests for task 8.2."""
from dataclasses import FrozenInstanceError

import pytest

from task_8_2_computer import Computer
from task_8_2_parts import CPU, RAM, Disk, Part

GOOD_SPEC = ("name", "characteristic", 1)
BAD_SPECS = [
    ("", "c", 1), ("n", "", 1), ("n", "c", -1), ("n", "c", "1"),
    ("n", "c", True), ("n", "c"), "not a spec", None,
]


@pytest.fixture
def computer():
    return Computer(
        ("Ryzen 5", "6 cores", 150),
        ("Fury", "16 GB", 40),
        ("Samsung", "1 TB", 80),
    )


def test_total_price(computer):
    assert computer.total_price() == 270


def test_spec_text(computer):
    assert computer.spec() == (
        "CPU: Ryzen 5 (6 cores) - 150.00\n"
        "RAM: Fury (16 GB) - 40.00\n"
        "Disk: Samsung (1 TB) - 80.00\n"
        "Total: 270.00"
    )


def test_computer_creates_its_own_parts(computer):
    cpu, ram, disk = computer.parts
    assert isinstance(cpu, CPU)
    assert isinstance(ram, RAM)
    assert isinstance(disk, Disk)
    assert all(isinstance(part, Part) for part in computer.parts)


def test_parts_cannot_be_changed_from_outside(computer):
    with pytest.raises(FrozenInstanceError):
        computer.parts[0].price = 1
    with pytest.raises(TypeError):
        computer.parts[0] = CPU("x", "y", 1)
    assert computer.total_price() == 270


def test_zero_price_is_allowed():
    free = Computer(("a", "b", 0), ("c", "d", 0), ("e", "f", 0))
    assert free.total_price() == 0


@pytest.mark.parametrize("bad", BAD_SPECS)
def test_invalid_specs(bad):
    with pytest.raises(ValueError):
        Computer(bad, GOOD_SPEC, GOOD_SPEC)
    with pytest.raises(ValueError):
        Computer(GOOD_SPEC, GOOD_SPEC, bad)
