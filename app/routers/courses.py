from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query

from app.schemas import CourseCreate, CourseRead
from app.repositories.courses import CourseRepository
from app.services.courses import CourseNotFoundError, CourseService

router = APIRouter(prefix="/courses", tags=["courses"])

CourseID = Annotated[int, Path(gt=0)]

CourseTitleQuery = Annotated[
    str | None,
    Query(min_length=1)
]

service = CourseService(CourseRepository())

@router.post("", response_model=CourseRead, status_code=201)
def create_course(course_data: CourseCreate):
    return service.create_course(course_data.title)

@router.get("", response_model=list[CourseRead])
def get_courses(title: CourseTitleQuery = None):    
    return service.list_courses(title)

@router.get("/{course_id}", response_model=CourseRead)
def get_course(course_id: CourseID):
    try:
        return service.get_course(course_id)
    except CourseNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))