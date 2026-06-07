from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.api.events import router as events_router
from app.api.readings import router as readings_router
from app.database import Base, engine, SessionLocal
from app.models import NotableEvent, WeatherReading


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="WatchAgent Weather Monitor",
    description="Weather monitoring API for Ottawa, Toronto, and Vancouver.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(readings_router)
app.include_router(events_router)


@app.get("/health")
def health_check():
    db: Session = SessionLocal()

    try:
        readings_stored = db.query(func.count(WeatherReading.id)).scalar()
        events_stored = db.query(func.count(NotableEvent.id)).scalar()

        return {
            "status": "ok",
            "readings_stored": readings_stored,
            "events_stored": events_stored,
        }
    finally:
        db.close()