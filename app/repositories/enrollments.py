from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Enrollment, Course, Student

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

    def report(self, student_id: int | None = None):
        stmt = (
            select(
                Enrollment.id.label("enrollment_id"),
                Student.name.label("student_name"),
                Course.title.label("course_title"),
            )
            .join(Student, Student.id == Enrollment.student_id)
            .join(Course, Course.id == Enrollment.course_id)
            .order_by(Course.title, Student.name)
        )
        if student_id is not None:
            stmt = stmt.where(Enrollment.student_id == student_id)
        return self.session.execute(stmt).all()