from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.repositories.courses import CourseRepository
from app.repositories.enrollments import EnrollmentRepository
from app.repositories.students import StudentRepository
from app.services.courses import CourseService
from app.services.enrollments import EnrollmentService
from app.services.students import StudentService

course_repository = CourseRepository()
enrollment_repository = EnrollmentRepository()

def get_session():
    with SessionLocal() as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

def get_student_service(session: SessionDep):
    return StudentService(session, StudentRepository(session))

def get_course_service():
    return CourseService(course_repository)

def get_enrollment_service():
    return EnrollmentService(enrollment_repository, student_repository, course_repository)