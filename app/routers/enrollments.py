from fastapi import APIRouter, HTTPException

from app.schemas import EnrollmentCreate, EnrollmentRead
from app.dependencies import enrollment_repository, student_repository, course_repository
from app.services.enrollments import EnrollmentService, AlreadyEnrolledError
from app.services.students import StudentNotFoundError
from app.services.courses import CourseNotFoundError

router = APIRouter(prefix="/enrollments", tags=["enrollments"])

service = EnrollmentService(enrollment_repository, student_repository, course_repository)

@router.post("", response_model=EnrollmentRead, status_code=201)
def enroll_student(enrollment_data: EnrollmentCreate):
    try:
        return service.enroll_student(enrollment_data.student_id, enrollment_data.course_id)
    except (StudentNotFoundError, CourseNotFoundError) as e:
        raise HTTPException(status_code=404, detail=str(e))
    except AlreadyEnrolledError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.get("", response_model=list[EnrollmentRead])
def get_enrollments():
    return service.list_enrollments()