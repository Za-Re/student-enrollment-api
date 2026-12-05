from datetime import datetime
from itertools import count

from pydantic import BaseModel

class CourseRecord(BaseModel):
    id: int
    title: str
    created_at: datetime

class CourseRepository:
    def __init__(self):
        self.courses: list[CourseRecord] = []
        self.course_id_counter = count(1)

    def add(self, title: str) -> CourseRecord:
        course = CourseRecord(
            id=next(self.course_id_counter),
            title=title,
            created_at=datetime.now()
        )
        self.courses.append(course)
        return course

    def list_all(self, title_filter: str | None = None) -> list[CourseRecord]:
        if title_filter:
            return [course for course in self.courses if title_filter.lower() in course.title.lower()]
        return list(self.courses)

    def get(self, course_id: int) -> CourseRecord | None:
        for course in self.courses:
            if course.id == course_id:
                return course
        return None