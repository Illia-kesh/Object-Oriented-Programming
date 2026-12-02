"""Tests for task 9.2."""
import pytest

from task_9_2_validation import ValidationError, collect_errors, validate_user

GOOD = {"name": "Ann", "age": 30, "email": "ann@example.com"}


def test_valid_user_passes():
    validate_user(GOOD)
    assert collect_errors(GOOD) == []


@pytest.mark.parametrize("field,value", [
    ("name", ""), ("name", 5), ("age", -1), ("age", 151), ("age", "30"),
    ("age", True), ("email", "nope"), ("email", None),
])
def test_first_error_names_the_field(field, value):
    with pytest.raises(ValidationError) as info:
        validate_user({**GOOD, field: value})
    assert info.value.field == field


def test_collect_errors_returns_everything():
    errors = collect_errors({"name": "", "age": -5, "email": "x"})
    assert [error.field for error in errors] == ["name", "age", "email"]


def test_missing_fields_are_errors():
    assert len(collect_errors({})) == 3


def test_not_a_dict():
    with pytest.raises(ValidationError):
        validate_user("user")
    assert collect_errors(None)[0].field == "user"
