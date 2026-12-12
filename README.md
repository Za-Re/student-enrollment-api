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

| Method | Path                                | Body                                         | Auth  | Success |
|--------|-------------------------------------|----------------------------------------------|-------|---------|
| GET    | `/health`                           |                                              |       | 200     |
| POST   | `/auth/login`                       | `{"username": "demo", "password": "..."}`    |       | 200     |
| POST   | `/students`                         | `{"name": "Sara"}`                           | Token | 201     |
| GET    | `/students?name=sa`                 |                                              | Token | 200     |
| GET    | `/students/{student_id}`            |                                              | Token | 200     |
| POST   | `/courses`                          | `{"title": "Databases", "description": "…"}` | Token | 201     |
| GET    | `/courses?title=data`               |                                              |       | 200     |
| GET    | `/courses/{course_id}`              |                                              |       | 200     |
| POST   | `/enrollments`                      | `{"student_id": 1, "course_id": 1}`          | Token | 201     |
| GET    | `/enrollments`                      |                                              | Token | 200     |
| GET    | `/reports/enrollments?student_id=1` |                                              | Token | 200     |

Protected routes need `Authorization: Bearer <token>`; tokens expire after 30 minutes. The demo user is `demo`, with the password from `DEMO_USER_PASSWORD` in `.env`.

```bash
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/auth/login -H "Content-Type: application/json" \
  -d '{"username":"demo","password":"<DEMO_USER_PASSWORD>"}' \
  | python3 -c 'import sys, json; print(json.load(sys.stdin)["access_token"])')
AUTH="Authorization: Bearer $TOKEN"

curl -i http://127.0.0.1:8000/health
curl -i -X POST http://127.0.0.1:8000/students -H "$AUTH" -H "Content-Type: application/json" -d '{"name":"Sara"}'
curl -i "http://127.0.0.1:8000/students?name=sa" -H "$AUTH"
curl -i http://127.0.0.1:8000/students/1 -H "$AUTH"
curl -i -X POST http://127.0.0.1:8000/courses -H "$AUTH" -H "Content-Type: application/json" -d '{"title":"Databases","description":"SQL basics"}'
curl -i "http://127.0.0.1:8000/courses?title=data"
curl -i http://127.0.0.1:8000/courses/1
curl -i -X POST http://127.0.0.1:8000/enrollments -H "$AUTH" -H "Content-Type: application/json" -d '{"student_id":1,"course_id":1}'
curl -i http://127.0.0.1:8000/enrollments -H "$AUTH"
curl -i "http://127.0.0.1:8000/reports/enrollments?student_id=1" -H "$AUTH"
```
