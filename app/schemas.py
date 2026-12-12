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

CourseDescription = Annotated[
    str | None,
    StringConstraints(min_length=1, max_length=500, strip_whitespace=True)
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
    name: str

class CourseCreate(BaseModel):
    title: CourseTitle
    description: CourseDescription = None

class CourseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    title: str
    description: str | None

class EnrollmentCreate(BaseModel):
    student_id: StudentId
    course_id: CourseId

class EnrollmentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    student_id: int
    course_id: int

class EnrollmentReport(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    enrollment_id: int
    student_name: str
    course_title: str

class LoginRequest(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
