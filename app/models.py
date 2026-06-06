from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, Float, Integer, String, Text, UniqueConstraint

from app.database import Base


class WeatherReading(Base):
    __tablename__ = "weather_readings"

    id = Column(Integer, primary_key=True, index=True)

    city = Column(String(50), nullable=False, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    reading_time = Column(DateTime, nullable=False, index=True)

    temperature_2m = Column(Float, nullable=False)
    apparent_temperature = Column(Float, nullable=False)
    precipitation = Column(Float, nullable=False)
    wind_speed_10m = Column(Float, nullable=False)
    weather_code = Column(Integer, nullable=False)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

#This directly supports the project requirement about avoiding duplicate readings.
    __table_args__ = (
        UniqueConstraint("city", "reading_time", name="uq_city_reading_time"),
    )


class NotableEvent(Base):
    __tablename__ = "notable_events"

    id = Column(Integer, primary_key=True, index=True)

    city = Column(String(50), nullable=False, index=True)
    event_type = Column(String(100), nullable=False, index=True)
    severity = Column(String(30), nullable=False)

    message = Column(String(255), nullable=False)
    reason = Column(Text, nullable=False)

    reading_time = Column(DateTime, nullable=False, index=True)

    temperature_2m = Column(Float, nullable=True)
    apparent_temperature = Column(Float, nullable=True)
    precipitation = Column(Float, nullable=True)
    wind_speed_10m = Column(Float, nullable=True)
    weather_code = Column(Integer, nullable=True)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )