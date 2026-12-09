"""Task 12.2: Course creates its own enrollments."""
from task_12_2_enrollment import Enrollment
from validators import require_positive_int, require_text


class Course:
    """GRASP Creator.

    The course contains the enrollments, records them and uses them
    most closely, so it is the one that creates each Enrollment.
    """

    def __init__(self, title, capacity):
        self._title = require_text(title, "title")
        self._capacity = require_positive_int(capacity, "capacity")
        self._enrollments = []

    def enroll(self, student):
        """Create and store an Enrollment; reject duplicates/overflow."""
        student = require_text(student, "student")
        if student in self.students():
            raise ValueError(f"{student} is already enrolled")
        if len(self._enrollments) >= self._capacity:
            raise ValueError("the course is full")
        enrollment = Enrollment(student, self._title)
        self._enrollments.append(enrollment)
        return enrollment

    def students(self):
        """Enrolled students as an immutable tuple."""
        return tuple(e.student for e in self._enrollments)
