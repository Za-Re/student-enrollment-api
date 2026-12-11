from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Course

class CourseRepository:
    def __init__(self, session: Session):
        self.session = session

    def add(self, title: str, description: str | None) -> Course:
        course = Course(title=title, description=description)
        self.session.add(course)
        self.session.flush()
        return course

    def list_all(self, title_filter: str | None = None) -> list[Course]:
        stmt = select(Course).order_by(Course.id)
        if title_filter:
            stmt = stmt.where(Course.title.icontains(title_filter, autoescape=True))
        return list(self.session.scalars(stmt))

    def get(self, course_id: int) -> Course| None:
        return self.session.get(Course, course_id)