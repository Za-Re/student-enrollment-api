from fastapi import FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, StringConstraints
from itertools import count
from typing import Annotated
from datetime import datetime
import time
import logging

app = FastAPI(title="Student Enrollment API")

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

@app.get("/health")
def health_check():
    return {"status": "ok"}

StudentName = Annotated[
    str,
    StringConstraints(min_length=1, max_length=100, strip_whitespace=True)
]

StudentID = Annotated[int, Path(gt=0)]

StudentNameQuery = Annotated[
    str | None,
    Query(min_length=1)
]

class StudentCreate(BaseModel):
    name: StudentName

class StudentRead(BaseModel):
    id: int
    name: StudentName

class StudentRecord(BaseModel):
    id: int
    name: StudentName
    created_at: datetime

students = []
student_id_counter = count(1)

@app.post("/students", response_model=StudentRead, status_code=201)
def create_student(student_data: StudentCreate):
    student = StudentRecord(
        id=next(student_id_counter),
        name=student_data.name,
        created_at=datetime.now()
    )
    
    students.append(student)
    return student

@app.get("/students", response_model=list[StudentRead])
def get_students(name: StudentNameQuery = None):
    if name:
        filtered_students = [
            student for student in students if name.lower() in student.name.lower()
        ]
        return filtered_students

    return students

@app.get("/students/{student_id}", response_model=StudentRead)
def get_student(student_id: StudentID):
    for student in students:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

logger = logging.getLogger(__name__)

@app.middleware("http")
async def log_requests(request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    duration_ms = (time.perf_counter() - start_time) * 1000
    logger.info(f"{request.method} {request.url.path} returned {response.status_code} in {duration_ms:.2f}ms")
    return response



