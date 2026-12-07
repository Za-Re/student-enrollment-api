from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Student

class StudentRepository:
    def __init__(self, session: Session):
        self.session = session

    def add(self, name: str) -> Student:
        student = Student(name=name)
        self.session.add(student)
        self.session.flush()
        return student
        

    def list_all(self, name_filter: str | None = None) -> list[Student]:
        stmt = select(Student).order_by(Student.id)
        if name_filter:
            stmt = stmt.where(Student.name.icontains(name_filter, autoescape=True))
        return list(self.session.scalars(stmt))

    def get(self, student_id: int) -> Student | None:
        return self.session.get(Student, student_id)