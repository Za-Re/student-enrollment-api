# student-enrollment-api

Student and course enrollment API built with FastAPI.

## Requirements

- Python 3.12+

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

API: http://127.0.0.1:8000 · Interactive docs: http://127.0.0.1:8000/docs

## Endpoints

| Method | Path                                | Body                                | Success |
|--------|-------------------------------------|-------------------------------------|---------|
| GET    | `/health`                           |                                     | 200     |
| POST   | `/students`                         | `{"name": "Sara"}`                  | 201     |
| GET    | `/students?name=sa`                 |                                     | 200     |
| GET    | `/students/{student_id}`            |                                     | 200     |
| POST   | `/courses`                          | `{"title": "Databases"}`            | 201     |
| GET    | `/courses?title=data`               |                                     | 200     |
| GET    | `/courses/{course_id}`              |                                     | 200     |
| POST   | `/enrollments`                      | `{"student_id": 1, "course_id": 1}` | 201     |
| GET    | `/enrollments`                      |                                     | 200     |
| GET    | `/reports/enrollments?student_id=1` |                                     | 200     |

```bash
curl -i http://127.0.0.1:8000/health
curl -i -X POST http://127.0.0.1:8000/students -H "Content-Type: application/json" -d '{"name":"Sara"}'
curl -i "http://127.0.0.1:8000/students?name=sa"
curl -i http://127.0.0.1:8000/students/1
curl -i -X POST http://127.0.0.1:8000/courses -H "Content-Type: application/json" -d '{"title":"Databases"}'
curl -i "http://127.0.0.1:8000/courses?title=data"
curl -i http://127.0.0.1:8000/courses/1
curl -i -X POST http://127.0.0.1:8000/enrollments -H "Content-Type: application/json" -d '{"student_id":1,"course_id":1}'
curl -i http://127.0.0.1:8000/enrollments
curl -i "http://127.0.0.1:8000/reports/enrollments?student_id=1"
```
