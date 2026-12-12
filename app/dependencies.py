from typing import Annotated

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import User
from app.repositories.courses import CourseRepository
from app.repositories.enrollments import EnrollmentRepository
from app.repositories.students import StudentRepository
from app.repositories.users import UserRepository
from app.services.courses import CourseService
from app.services.enrollments import EnrollmentService
from app.services.students import StudentService
from app.services.auth import AuthService
from app.security import JWT_ALGORITHM, JWT_SECRET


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
        session,
        EnrollmentRepository(session),
        StudentRepository(session),
        CourseRepository(session),
    )

def get_auth_service(session: SessionDep):
    return AuthService(UserRepository(session))


bearer = HTTPBearer(auto_error=False)

UNAUTHORIZED = HTTPException(
    status_code=401,
    detail="Not authenticated",
    headers={"WWW-Authenticate": "Bearer"},
)


def get_current_user(
    session: SessionDep,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
) -> User:
    if credentials is None:
        raise UNAUTHORIZED
    try:
        payload = jwt.decode(
            credentials.credentials,
            JWT_SECRET,
            algorithms=[JWT_ALGORITHM],
            options={"require": ["exp", "sub"]},
        )
    except jwt.InvalidTokenError:
        raise UNAUTHORIZED
    user = UserRepository(session).get_by_username(payload["sub"])
    if user is None:
        raise UNAUTHORIZED
    return user