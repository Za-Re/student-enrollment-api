from pydantic import BaseModel, StringConstraints
from typing import Annotated

StudentName = Annotated[
    str,
    StringConstraints(min_length=1, max_length=100, strip_whitespace=True)
]


class StudentCreate(BaseModel):
    name: StudentName


class StudentRead(BaseModel):
    id: int
    name: StudentName
