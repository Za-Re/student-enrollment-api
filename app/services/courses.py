from sqlalchemy.orm import Session

from app.models import Course
from app.repositories.courses import CourseRepository

class CourseNotFoundError(Exception):
    pass

class CourseService:
    def __init__(self, session: Session, repository: CourseRepository):
        self.session = session
        self.repository = repository

    def create_course(self, title: str, description: str | None) -> Course:
        course = self.repository.add(title, description)
        self.session.commit()
        return course

    def list_courses(self, title_filter: str | None = None) -> list[Course]:
        return self.repository.list_all(title_filter)

    def get_course(self, course_id: int) -> Course:
       course = self.repository.get(course_id)
       if course is None:
           raise CourseNotFoundError(f"Course with ID {course_id} not found.")
       return course