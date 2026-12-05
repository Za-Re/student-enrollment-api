from app.repositories.courses import CourseRepository, CourseRecord

class CourseNotFoundError(Exception):
    pass

class CourseService:
    def __init__(self, repository: CourseRepository):
        self.repository = repository

    def create_course(self, title: str) -> CourseRecord:
        return self.repository.add(title)

    def list_courses(self, title_filter: str | None = None) -> list[CourseRecord]:
        return self.repository.list_all(title_filter)

    def get_course(self, course_id: int) -> CourseRecord:
       course = self.repository.get(course_id)
       if course is None:
           raise CourseNotFoundError(f"Course with ID {course_id} not found.")
       return course