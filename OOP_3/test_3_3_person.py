"""Tests for task 3.3."""
import pytest

from task_3_3_person import Person


def test_name_is_stripped():
    assert Person("  Ann  ", 20).name == "Ann"


def test_age_boundaries_are_allowed():
    assert Person("A", 0).age == 0
    assert Person("A", 150).age == 150


@pytest.mark.parametrize("age", [-1, 151, 20.5, "20", None, True])
def test_invalid_age(age):
    with pytest.raises(ValueError):
        Person("Ann", age)


@pytest.mark.parametrize("name", ["", "   ", None, 7])
def test_invalid_name(name):
    with pytest.raises(ValueError):
        Person(name, 20)


def test_setters_validate_and_keep_old_value():
    person = Person("Ann", 20)
    with pytest.raises(ValueError):
        person.age = 200
    with pytest.raises(ValueError):
        person.name = ""
    assert (person.name, person.age) == ("Ann", 20)


def test_is_adult_is_read_only_and_follows_age():
    person = Person("Ann", 17)
    assert not person.is_adult
    person.age = 18
    assert person.is_adult
    with pytest.raises(AttributeError):
        person.is_adult = False
