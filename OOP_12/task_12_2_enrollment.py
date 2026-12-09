"""Task 12.2: Enrollment, a record of one student in one course."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Enrollment:
    """An immutable (student, course) record."""

    student: str
    course_title: str
