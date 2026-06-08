from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
import os
import time

from dotenv import load_dotenv

from app.database import Base, engine, SessionLocal
from app.event_detector import detect_events_for_reading
from app.models import NotableEvent, WeatherReading
from app.weather_client import fetch_all_cities_weather


load_dotenv()
POLL_INTERVAL_SECONDS = int(os.getenv("POLL_INTERVAL_SECONDS", "300"))

def save_weather_reading(db: Session, reading_data: dict) -> WeatherReading | None:
    reading = WeatherReading(**reading_data)

    try:
        db.add(reading)
        db.commit()
        db.refresh(reading)
        return reading
    except IntegrityError:
        db.rollback()
        return None


def save_events_for_reading(db: Session, reading: WeatherReading) -> int:
    event_data_list = detect_events_for_reading(reading)

    for event_data in event_data_list:
        db.add(NotableEvent(**event_data))

    db.commit()

    return len(event_data_list)


def poll_once() -> dict:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    stored_count = 0
    duplicate_count = 0
    events_created = 0
    errors = []

    try:
        readings = fetch_all_cities_weather()

        for reading_data in readings:
            saved_reading = save_weather_reading(db, reading_data)

            if saved_reading is None:
                duplicate_count += 1
            else:
                stored_count += 1
                events_created += save_events_for_reading(db, saved_reading)

        return {
            "stored": stored_count,
            "duplicates": duplicate_count,
            "events_created": events_created,
            "errors": errors,
        }
    except Exception as exc:
        db.rollback()
        errors.append(str(exc))
        return {
            "stored": stored_count,
            "duplicates": duplicate_count,
            "events_created": events_created,
            "errors": errors,
        }
    finally:
        db.close()


def run_forever() -> None:
    while True:
        result = poll_once()
        print(result, flush=True)
        time.sleep(POLL_INTERVAL_SECONDS)


if __name__ == "__main__":
    mode = os.getenv("POLLER_MODE", "forever")

    if mode == "once":
        print(poll_once(), flush=True)
    else:
        run_forever()