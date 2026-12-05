from datetime import datetime
from itertools import count

from pydantic import BaseModel

class StudentRecord(BaseModel):
    id: int
    name: str
    created_at: datetime

class StudentRepository:
    def __init__(self):
        self.students: list[StudentRecord] = []
        self.student_id_counter = count(1)

    def add(self, name: str) -> StudentRecord:
        student = StudentRecord(
            id=next(self.student_id_counter),
            name=name,
            created_at=datetime.now()
        )
        self.students.append(student)
        return student

    def list_all(self, name_filter: str | None = None) -> list[StudentRecord]:
        if name_filter:
            return [student for student in self.students if name_filter.lower() in student.name.lower()]
        return list(self.students)

    def get(self, student_id: int) -> StudentRecord | None:
        for student in self.students:
            if student.id == student_id:
                return student
        return None