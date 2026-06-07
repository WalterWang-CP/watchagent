from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import WeatherReading
from app.weather_client import fetch_all_cities_weather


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


def poll_once() -> dict:
    db = SessionLocal()

    stored_count = 0
    duplicate_count = 0
    errors = []

    try:
        readings = fetch_all_cities_weather()

        for reading_data in readings:
            saved_reading = save_weather_reading(db, reading_data)

            if saved_reading is None:
                duplicate_count += 1
            else:
                stored_count += 1

        return {
            "stored": stored_count,
            "duplicates": duplicate_count,
            "errors": errors,
        }
    except Exception as exc:
        errors.append(str(exc))
        return {
            "stored": stored_count,
            "duplicates": duplicate_count,
            "errors": errors,
        }
    finally:
        db.close()


if __name__ == "__main__":
    result = poll_once()
    print(result)