"""Tests for task 10.1."""
from dataclasses import asdict, replace

from task_10_1_dataclasses import Point, Student


def test_eq_and_repr():
    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) != Point(2, 1)
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"


def test_points_sort_by_x_then_y():
    points = [Point(2, 1), Point(1, 5), Point(1, 2)]
    assert sorted(points) == [Point(1, 2), Point(1, 5), Point(2, 1)]
    assert Point(0, 9) < Point(1, 0)


def test_student_defaults():
    student = Student("Ann")
    assert student.group == "KN-21"
    assert student.grades == []


def test_students_do_not_share_grades():
    first, second = Student("A"), Student("B")
    first.grades.append(5)
    assert second.grades == []


def test_asdict_makes_a_plain_copy():
    student = Student("Ann", grades=[5])
    data = asdict(student)
    assert data == {"name": "Ann", "group": "KN-21", "grades": [5]}
    data["grades"].append(1)
    assert student.grades == [5]


def test_replace_returns_a_new_object():
    student = Student("Ann", "KN-21", [5])
    other = replace(student, group="KN-22")
    assert other.group == "KN-22"
    assert student.group == "KN-21"
    assert other is not student
