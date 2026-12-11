import os

from app.security import hash_password, verify_password
from sqlalchemy import select

from app.database import SessionLocal
from app.models import Course, Enrollment, Student, User


def get_or_create(session, model, **fields):
    obj = session.scalar(select(model).filter_by(**fields))
    if obj is None:
        obj = model(**fields)
        session.add(obj)
        session.flush()   # gives obj an id for the enrollments
    return obj

def main():
    demo_user_password = os.environ["DEMO_USER_PASSWORD"]

    with SessionLocal() as session:
        sara = get_or_create(session, Student, name="Sara")
        john = get_or_create(session, Student, name="John")
        maria = get_or_create(session, Student, name="Maria")

        math = get_or_create(session, Course, title="Math")
        physics = get_or_create(session, Course, title="Physics")

        get_or_create(session, Enrollment, student_id=sara.id, course_id=math.id)
        get_or_create(session, Enrollment, student_id=sara.id, course_id=physics.id)
        get_or_create(session, Enrollment, student_id=john.id, course_id=math.id)

        user = session.scalar(select(User).where(User.username == "demo"))
        if user is None:
            session.add(User(username="demo", password_hash=hash_password(demo_user_password)))
        elif not verify_password(user.password_hash, demo_user_password):
            user.password_hash = hash_password(demo_user_password)
        
        session.commit()

    print("Seed completed.")

if __name__ == "__main__":
    main()