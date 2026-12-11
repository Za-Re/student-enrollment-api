# student-enrollment-api

Student and course enrollment API built with FastAPI and PostgreSQL.

## Requirements

- Docker with Docker Compose

## Run

```bash
cp .env.example .env          # set your own values
docker compose up -d --build db backend
docker compose run --rm backend alembic upgrade head
docker compose run --rm backend python -m app.seed    # optional demo data, safe to rerun
```

API: http://127.0.0.1:8000 · Interactive docs: http://127.0.0.1:8000/docs

## Backup & restore

```bash
mkdir -p backups
docker compose exec -T db sh -c 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc' > backups/app.dump

# restore into a separate, empty database
docker compose exec -T db sh -c 'createdb -U "$POSTGRES_USER" restore_check'
docker compose exec -T db sh -c 'pg_restore -U "$POSTGRES_USER" -d restore_check --no-owner' < backups/app.dump
```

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
