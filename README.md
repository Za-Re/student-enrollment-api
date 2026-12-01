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

| Method | Path      | Response              |
|--------|-----------|-----------------------|
| GET    | `/health` | `200 {"status":"ok"}` |

```bash
curl -i http://127.0.0.1:8000/health
```
