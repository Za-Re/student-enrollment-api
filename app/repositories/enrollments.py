from datetime import datetime
from itertools import count

from pydantic import BaseModel

class EnrollmentRecord(BaseModel):
    id: int
    student_id: int
    course_id: int
    created_at: datetime

class EnrollmentRepository:
    def __init__(self):
        self.enrollments: list[EnrollmentRecord] = []
        self.enrollment_id_counter = count(1)

    def find(self, student_id: int, course_id: int) -> EnrollmentRecord | None:
        for enrollment in self.enrollments:
            if enrollment.student_id == student_id and enrollment.course_id == course_id:
                return enrollment
        return None

    def add(self, student_id: int, course_id: int) -> EnrollmentRecord:
        enrollment = EnrollmentRecord(
            id=next(self.enrollment_id_counter),
            student_id=student_id,
            course_id=course_id,
            created_at=datetime.now()
        )
        self.enrollments.append(enrollment)
        return enrollment

    def list_all(self) -> list[EnrollmentRecord]:
        return list(self.enrollments)