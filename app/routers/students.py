from datetime import datetime
from itertools import count
from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query
from pydantic import BaseModel

from app.schemas import StudentCreate, StudentName, StudentRead

router = APIRouter(prefix="/students", tags=["students"])

StudentID = Annotated[int, Path(gt=0)]

StudentNameQuery = Annotated[
    str | None,
    Query(min_length=1)
]


class StudentRecord(BaseModel):
    id: int
    name: StudentName
    created_at: datetime


students = []
student_id_counter = count(1)


@router.post("", response_model=StudentRead, status_code=201)
def create_student(student_data: StudentCreate):
    student = StudentRecord(
        id=next(student_id_counter),
        name=student_data.name,
        created_at=datetime.now()
    )

    students.append(student)
    return student


@router.get("", response_model=list[StudentRead])
def get_students(name: StudentNameQuery = None):
    if name:
        filtered_students = [
            student for student in students if name.lower() in student.name.lower()
        ]
        return filtered_students

    return students


@router.get("/{student_id}", response_model=StudentRead)
def get_student(student_id: StudentID):
    for student in students:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")
