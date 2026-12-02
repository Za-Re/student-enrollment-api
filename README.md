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

| Method | Path                     | Body               | Success |
|--------|--------------------------|--------------------|---------|
| GET    | `/health`                |                    | 200     |
| POST   | `/students`              | `{"name": "Sara"}` | 201     |
| GET    | `/students?name=sa`      |                    | 200     |
| GET    | `/students/{student_id}` |                    | 200     |

```bash
curl -i http://127.0.0.1:8000/health
curl -i -X POST http://127.0.0.1:8000/students -H "Content-Type: application/json" -d '{"name":"Sara"}'
curl -i "http://127.0.0.1:8000/students?name=sa"
curl -i http://127.0.0.1:8000/students/1
```
