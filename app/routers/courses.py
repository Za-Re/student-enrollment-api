from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query, Depends

from app.schemas import CourseCreate, CourseRead
from app.dependencies import get_course_service, get_current_user
from app.services.courses import CourseNotFoundError, CourseService

router = APIRouter(prefix="/courses", tags=["courses"])

CourseID = Annotated[int, Path(gt=0)]

CourseTitleQuery = Annotated[
    str | None,
    Query(min_length=1)
]

@router.post("", response_model=CourseRead, status_code=201, dependencies=[Depends(get_current_user)])
def create_course(course_data: CourseCreate,
                  service: Annotated[CourseService, Depends(get_course_service)]):
    return service.create_course(course_data.title, course_data.description)

@router.get("", response_model=list[CourseRead])
def get_courses(service: Annotated[CourseService, Depends(get_course_service)],
                title: CourseTitleQuery = None):
    return service.list_courses(title)

@router.get("/{course_id}", response_model=CourseRead)
def get_course(course_id: CourseID,
               service: Annotated[CourseService, Depends(get_course_service)]):
    try:
        return service.get_course(course_id)
    except CourseNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))