from datetime import datetime

from app.event_detector import detect_events_for_reading
from app.models import WeatherReading


def make_reading(
    city="Ottawa",
    temperature_2m=20.0,
    apparent_temperature=20.0,
    precipitation=0.0,
    wind_speed_10m=10.0,
    weather_code=0,
):
    return WeatherReading(
        city=city,
        latitude=45.42,
        longitude=-75.69,
        reading_time=datetime(2026, 6, 6, 12, 0),
        temperature_2m=temperature_2m,
        apparent_temperature=apparent_temperature,
        precipitation=precipitation,
        wind_speed_10m=wind_speed_10m,
        weather_code=weather_code,
    )


def test_heavy_precipitation_creates_event():
    reading = make_reading(precipitation=3.0)

    events = detect_events_for_reading(reading)

    assert len(events) == 1
    assert events[0]["event_type"] == "heavy_precipitation"
    assert events[0]["city"] == "Ottawa"
    assert "Precipitation was 3.0 mm" in events[0]["reason"]


def test_strong_wind_creates_event():
    reading = make_reading(wind_speed_10m=50.0)

    events = detect_events_for_reading(reading)

    assert len(events) == 1
    assert events[0]["event_type"] == "strong_wind"
    assert events[0]["severity"] == "medium"
    assert "Wind speed was 50.0 km/h" in events[0]["reason"]


def test_feels_like_gap_creates_event():
    reading = make_reading(
        temperature_2m=5.0,
        apparent_temperature=-4.0,
    )

    events = detect_events_for_reading(reading)

    assert len(events) == 1
    assert events[0]["event_type"] == "feels_like_gap"
    assert "gap of 9.0°C" in events[0]["reason"]


def test_normal_reading_creates_no_event():
    reading = make_reading(
        temperature_2m=20.0,
        apparent_temperature=21.0,
        precipitation=0.0,
        wind_speed_10m=15.0,
    )

    events = detect_events_for_reading(reading)

    assert events == []


def test_one_reading_can_create_multiple_events():
    reading = make_reading(
        temperature_2m=10.0,
        apparent_temperature=0.0,
        precipitation=4.0,
        wind_speed_10m=55.0,
    )

    events = detect_events_for_reading(reading)

    event_types = [event["event_type"] for event in events]

    assert len(events) == 3
    assert "heavy_precipitation" in event_types
    assert "strong_wind" in event_types
    assert "feels_like_gap" in event_types