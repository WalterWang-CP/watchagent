from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import NotableEvent
from app.schemas import NotableEventResponse

router = APIRouter()


@router.get("/events", response_model=list[NotableEventResponse])
def get_events(
    city: str | None = None,
    limit: int = Query(default=50, ge=1, le=500),
    db: Session = Depends(get_db),
):
    query = db.query(NotableEvent)

    if city:
        query = query.filter(NotableEvent.city == city)

    events = (
        query.order_by(NotableEvent.reading_time.desc())
        .limit(limit)
        .all()
    )

    return events