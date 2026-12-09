"""Tests for task 12.2."""
import pytest

from task_12_2_course import Course
from task_12_2_enrollment import Enrollment


def test_enroll_creates_an_enrollment():
    course = Course("OOP", 2)
    enrollment = course.enroll("Ann")
    assert enrollment == Enrollment("Ann", "OOP")
    assert course.students() == ("Ann",)


def test_duplicate_is_rejected():
    course = Course("OOP", 2)
    course.enroll("Ann")
    with pytest.raises(ValueError):
        course.enroll("Ann")
    assert course.students() == ("Ann",)


def test_overflow_is_rejected():
    course = Course("OOP", 1)
    course.enroll("Ann")
    with pytest.raises(ValueError):
        course.enroll("Bob")
    assert len(course.students()) == 1


def test_students_is_an_immutable_tuple():
    course = Course("OOP", 3)
    course.enroll("Ann")
    assert isinstance(course.students(), tuple)
    with pytest.raises(AttributeError):
        course.students().append("Eve")


@pytest.mark.parametrize("title,capacity", [
    ("", 1), ("OOP", 0), ("OOP", -1), ("OOP", "3"), (None, 1),
])
def test_invalid_course(title, capacity):
    with pytest.raises(ValueError):
        Course(title, capacity)


def test_invalid_student():
    with pytest.raises(ValueError):
        Course("OOP", 1).enroll("  ")
