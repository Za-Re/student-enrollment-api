from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.dependencies import get_enrollment_service, get_current_user
from app.schemas import EnrollmentReport
from app.services.enrollments import EnrollmentService

router = APIRouter(prefix="/reports", tags=["reports"], dependencies=[Depends(get_current_user)])

StudentIdQuery = Annotated[
    int | None, 
    Query(gt=0)
]

@router.get("/enrollments", response_model=list[EnrollmentReport])
def enrollment_report(
    service: Annotated[EnrollmentService, Depends(get_enrollment_service)],
    student_id: StudentIdQuery = None,
):
    return service.enrollment_report(student_id)

