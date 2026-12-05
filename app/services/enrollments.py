from app.repositories.enrollments import EnrollmentRepository, EnrollmentRecord
from app.repositories.students import StudentRepository
from app.repositories.courses import CourseRepository
from app.services.students import StudentNotFoundError
from app.services.courses import CourseNotFoundError

class AlreadyEnrolledError(Exception):
    pass

class EnrollmentService:
    def __init__(self, repository: EnrollmentRepository, student_repository: StudentRepository, course_repository: CourseRepository):
        self.repository = repository
        self.student_repository = student_repository
        self.course_repository = course_repository

    def enroll_student(self, student_id: int, course_id: int) -> EnrollmentRecord:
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

        return self.repository.add(student_id, course_id)

    def list_enrollments(self) -> list[EnrollmentRecord]:
        return self.repository.list_all()