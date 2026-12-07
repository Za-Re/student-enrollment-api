from sqlalchemy.orm import Session

from app.models import Student
from app.repositories.students import StudentRepository

class StudentNotFoundError(Exception):
    pass

class StudentService:
    def __init__(self, session: Session, repository: StudentRepository):
        self.session = session
        self.repository = repository

    def create_student(self, name: str) -> Student:
        student = self.repository.add(name)
        self.session.commit()
        return student

    def list_students(self, name_filter: str | None = None) -> list[Student]:
        return self.repository.list_all(name_filter)

    def get_student(self, student_id: int) -> Student:
        student = self.repository.get(student_id)
        if student is None:
            raise StudentNotFoundError(f"Student with ID {student_id} not found.")
        return student