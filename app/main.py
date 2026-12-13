import logging
import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import students, courses, enrollments, reports, auth


app = FastAPI(title="Student Enrollment API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8081"],
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


@app.middleware("http")
async def log_requests(request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    duration_ms = (time.perf_counter() - start_time) * 1000
    logger.info(f"{request.method} {request.url.path} returned {response.status_code} in {duration_ms:.2f}ms")
    return response


@app.get("/health")
def health_check():
    return {"status": "ok"}


app.include_router(students.router)
app.include_router(courses.router)
app.include_router(enrollments.router)
app.include_router(reports.router)
app.include_router(auth.router)
