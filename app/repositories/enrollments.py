from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Enrollment

class EnrollmentRepository:
    def __init__(self, session: Session):
        self.session = session

    def find(self, student_id: int, course_id: int) -> Enrollment | None:
        stmt = select(Enrollment).where(
            Enrollment.student_id == student_id,
            Enrollment.course_id == course_id,
        )
        return self.session.scalar(stmt)

    def add(self, student_id: int, course_id: int) -> Enrollment:
        enrollment = Enrollment(student_id=student_id, course_id=course_id)
        self.session.add(enrollment)
        self.session.flush()
        return enrollment

    def list_all(self) -> list[Enrollment]:
        stmt = select(Enrollment).order_by(Enrollment.id)
        return list(self.session.scalars(stmt))