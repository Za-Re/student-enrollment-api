from app.repositories.students import StudentRepository, StudentRecord

class StudentNotFoundError(Exception):
    pass

class StudentService:
    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def create_student(self, name: str) -> StudentRecord:
        return self.repository.add(name)

    def list_students(self, name_filter: str | None = None) -> list[StudentRecord]:
        return self.repository.list_all(name_filter)

    def get_student(self, student_id: int) -> StudentRecord:
        student = self.repository.get(student_id)
        if student is None:
            raise StudentNotFoundError(f"Student with ID {student_id} not found.")
        return student