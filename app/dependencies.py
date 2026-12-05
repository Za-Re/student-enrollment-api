from app.repositories.courses import CourseRepository
from app.repositories.enrollments import EnrollmentRepository
from app.repositories.students import StudentRepository

student_repository = StudentRepository()
course_repository = CourseRepository()
enrollment_repository = EnrollmentRepository()