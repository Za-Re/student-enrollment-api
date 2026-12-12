from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query, Depends

from app.schemas import StudentCreate, StudentRead
from app.dependencies import get_student_service, get_current_user
from app.services.students import StudentNotFoundError, StudentService

router = APIRouter(prefix="/students", tags=["students"], dependencies=[Depends(get_current_user)])

StudentID = Annotated[int, Path(gt=0)]

StudentNameQuery = Annotated[
    str | None,
    Query(min_length=1)
]

@router.post("", response_model=StudentRead, status_code=201)
def create_student(student_data: StudentCreate,
                   service: Annotated[StudentService, Depends(get_student_service)]):
    return service.create_student(student_data.name)


@router.get("", response_model=list[StudentRead])
def get_students(service: Annotated[StudentService, Depends(get_student_service)],
                 name: StudentNameQuery = None):
    return service.list_students(name)

@router.get("/{student_id}", response_model=StudentRead)
def get_student(student_id: StudentID,
                service: Annotated[StudentService, Depends(get_student_service)]):
    try:
        return service.get_student(student_id)
    except StudentNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))    
