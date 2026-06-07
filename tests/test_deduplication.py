from datetime import datetime

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.models import WeatherReading
from app.poller import save_weather_reading


def create_test_db():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine,
    )

    Base.metadata.create_all(bind=engine)

    return TestingSessionLocal()


def make_reading_data():
    return {
        "city": "Ottawa",
        "latitude": 45.42,
        "longitude": -75.69,
        "reading_time": datetime(2026, 6, 6, 12, 0),
        "temperature_2m": 20.0,
        "apparent_temperature": 21.0,
        "precipitation": 0.0,
        "wind_speed_10m": 10.0,
        "weather_code": 0,
    }


def test_duplicate_city_and_reading_time_is_not_stored_twice():
    db = create_test_db()

    try:
        first_result = save_weather_reading(db, make_reading_data())
        second_result = save_weather_reading(db, make_reading_data())

        readings_count = db.query(WeatherReading).count()

        assert first_result is not None
        assert second_result is None
        assert readings_count == 1
    finally:
        db.close()


def test_same_time_different_city_is_allowed():
    db = create_test_db()

    try:
        ottawa_data = make_reading_data()

        toronto_data = make_reading_data()
        toronto_data["city"] = "Toronto"
        toronto_data["latitude"] = 43.70
        toronto_data["longitude"] = -79.42

        first_result = save_weather_reading(db, ottawa_data)
        second_result = save_weather_reading(db, toronto_data)

        readings_count = db.query(WeatherReading).count()

        assert first_result is not None
        assert second_result is not None
        assert readings_count == 2
    finally:
        db.close()


def test_same_city_different_time_is_allowed():
    db = create_test_db()

    try:
        first_data = make_reading_data()

        second_data = make_reading_data()
        second_data["reading_time"] = datetime(2026, 6, 6, 13, 0)

        first_result = save_weather_reading(db, first_data)
        second_result = save_weather_reading(db, second_data)

        readings_count = db.query(WeatherReading).count()

        assert first_result is not None
        assert second_result is not None
        assert readings_count == 2
    finally:
        db.close()