from app.repositories.courses import CourseRepository
from app.repositories.enrollments import EnrollmentRepository
from app.repositories.students import StudentRepository
from app.services.students import StudentService
from app.services.courses import CourseService
from app.services.enrollments import EnrollmentService

student_repository = StudentRepository()
course_repository = CourseRepository()
enrollment_repository = EnrollmentRepository()

def get_student_service():
    return StudentService(student_repository)

def get_course_service():
    return CourseService(course_repository)

def get_enrollment_service():
    return EnrollmentService(enrollment_repository, student_repository, course_repository)