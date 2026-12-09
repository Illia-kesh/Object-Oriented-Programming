"""Task 3.8: Student with an immutable id and protected grades."""
from validators import (
    require_in_range, require_positive_int, require_text,
)

MIN_GRADE, MAX_GRADE = 0, 100


class Student:
    """A student; grades change only through add_grade."""

    def __init__(self, student_id, name):
        self._id = require_positive_int(student_id, "student_id")
        self.name = name
        self._grades = []

    @property
    def id(self):
        """Student id (read-only)."""
        return self._id

    @property
    def name(self):
        """Student name (never empty)."""
        return self._name

    @name.setter
    def name(self, value):
        self._name = require_text(value, "name")

    @property
    def grades(self):
        """Grades as a tuple, so they cannot be changed from outside."""
        return tuple(self._grades)

    def add_grade(self, grade):
        """Add a grade from 0 to 100."""
        value = require_in_range(grade, "grade", (MIN_GRADE, MAX_GRADE))
        self._grades.append(value)


def main():
    """Add grades and read them back."""
    student = Student(1, "Ann")
    student.add_grade(90)
    student.add_grade(75.5)
    print(student.id, student.name, student.grades)


if __name__ == "__main__":
    main()
