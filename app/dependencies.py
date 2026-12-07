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

enrollment_repository = EnrollmentRepository()

def get_session():
    with SessionLocal() as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

def get_student_service(session: SessionDep):
    return StudentService(session, StudentRepository(session))

def get_course_service(session: SessionDep):
    return CourseService(session, CourseRepository(session))

def get_enrollment_service(session: SessionDep):
    return EnrollmentService(
        enrollment_repository,
        StudentRepository(session),
        CourseRepository(session),
    )