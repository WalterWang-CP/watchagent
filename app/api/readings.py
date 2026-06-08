from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import WeatherReading
from app.schemas import WeatherReadingResponse

router = APIRouter()


@router.get("/readings", response_model=list[WeatherReadingResponse])
def get_readings(
    city: str | None = None,
    limit: int = Query(default=50, ge=1, le=500),
    db: Session = Depends(get_db),
):
    query = db.query(WeatherReading)

    if city:
        query = query.filter(WeatherReading.city == city)

    readings = (
    query.order_by(
        WeatherReading.reading_time.desc(),
        WeatherReading.city.asc(),
    )
    .limit(limit)
    .all()
)

    return readings