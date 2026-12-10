from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models import Enrollment

from app.repositories.enrollments import EnrollmentRepository
from app.repositories.students import StudentRepository
from app.repositories.courses import CourseRepository
from app.services.students import StudentNotFoundError
from app.services.courses import CourseNotFoundError

class AlreadyEnrolledError(Exception):
    pass

class EnrollmentService:
    def __init__(self, session: Session, repository: EnrollmentRepository, student_repository: StudentRepository, course_repository: CourseRepository):
        self.session = session
        self.repository = repository
        self.student_repository = student_repository
        self.course_repository = course_repository

    def enroll_student(self, student_id: int, course_id: int) -> Enrollment:
        # Check if the student exists
        student = self.student_repository.get(student_id)
        if student is None:
            raise StudentNotFoundError(f"Student with ID {student_id} not found.")

        # Check if the course exists
        course = self.course_repository.get(course_id)
        if course is None:
            raise CourseNotFoundError(f"Course with ID {course_id} not found.")

        # Check if the enrollment already exists
        existing_enrollment = self.repository.find(student_id, course_id)
        if existing_enrollment is not None:
            raise AlreadyEnrolledError(f"Enrollment for student {student_id} and course {course_id} already exists.")   

        try:
            enrollment = self.repository.add(student_id, course_id)
            self.session.commit()
        except IntegrityError as e:
            self.session.rollback()
            if e.orig.diag.constraint_name == "uq_enrollments_student_course":
                raise AlreadyEnrolledError(f"Enrollment for student {student_id} and course {course_id} already exists.") from e
            raise
        return enrollment

    def list_enrollments(self) -> list[Enrollment]:
        return self.repository.list_all()

    def enrollment_report(self, student_id: int | None = None):
        return self.repository.report(student_id)