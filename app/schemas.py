from pydantic import BaseModel, Field, StringConstraints, ConfigDict
from typing import Annotated

StudentName = Annotated[
    str,
    StringConstraints(min_length=1, max_length=100, strip_whitespace=True)
]

CourseTitle = Annotated[
    str,
    StringConstraints(min_length=1, max_length=100, strip_whitespace=True)
]

StudentId = Annotated[
    int,
    Field(gt=0)
]

CourseId = Annotated[
    int,
    Field(gt=0)
]

class StudentCreate(BaseModel):
    name: StudentName

class StudentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    name: StudentName

class CourseCreate(BaseModel):
    title: CourseTitle

class CourseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    title: CourseTitle

class EnrollmentCreate(BaseModel):
    student_id: StudentId
    course_id: CourseId

class EnrollmentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    student_id: StudentId
    course_id: CourseId

class EnrollmentReport(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    enrollment_id: int
    student_name: str
    course_title: str