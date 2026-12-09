"""Tests for task 3.8."""
import pytest

from task_3_8_student import Student


def test_basic_data():
    student = Student(7, "  Ann ")
    assert (student.id, student.name) == (7, "Ann")
    assert student.grades == ()


def test_id_is_read_only():
    student = Student(1, "Ann")
    with pytest.raises(AttributeError):
        student.id = 2


def test_grades_cannot_be_changed_from_outside():
    student = Student(1, "Ann")
    student.add_grade(80)
    assert isinstance(student.grades, tuple)
    with pytest.raises(AttributeError):
        student.grades.append(100)
    with pytest.raises(TypeError):
        student.grades[0] = 100
    assert student.grades == (80,)


def test_an_old_snapshot_does_not_change():
    student = Student(1, "Ann")
    student.add_grade(80)
    before = student.grades
    student.add_grade(90)
    assert before == (80,)


@pytest.mark.parametrize("bad", [-1, 101, "90", None, True])
def test_invalid_grades(bad):
    student = Student(1, "Ann")
    with pytest.raises(ValueError):
        student.add_grade(bad)
    assert student.grades == ()


def test_grade_boundaries():
    student = Student(1, "Ann")
    student.add_grade(0)
    student.add_grade(100)
    assert student.grades == (0, 100)


@pytest.mark.parametrize("student_id,name", [
    (0, "A"), (-1, "A"), ("1", "A"), (1, ""), (1, None),
])
def test_invalid_construction(student_id, name):
    with pytest.raises(ValueError):
        Student(student_id, name)
