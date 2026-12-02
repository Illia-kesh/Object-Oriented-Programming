"""Tests for task 9.9."""
import dataclasses

import pytest

from task_9_9_result import Err, Ok, parse_int, safe_div, unwrap_or


def test_safe_div():
    assert safe_div(6, 3) == Ok(2)
    assert safe_div(1, 0) == Err("division by zero")


def test_parse_int():
    assert parse_int("42") == Ok(42)
    assert parse_int(" 7 ") == Ok(7)
    assert not parse_int("x").ok
    assert not parse_int(None).ok


def test_flags():
    assert Ok(1).ok and not Err("e").ok


def test_unwrap_or():
    assert unwrap_or(parse_int("5"), 0) == 5
    assert unwrap_or(parse_int("no"), 0) == 0


def test_results_are_immutable():
    with pytest.raises(dataclasses.FrozenInstanceError):
        Ok(1).value = 2
