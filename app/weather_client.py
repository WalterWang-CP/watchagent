from datetime import datetime
from typing import Any

import httpx


OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"

CITIES = {
    "Ottawa": {
        "latitude": 45.42,
        "longitude": -75.69,
    },
    "Toronto": {
        "latitude": 43.70,
        "longitude": -79.42,
    },
    "Vancouver": {
        "latitude": 49.25,
        "longitude": -123.12,
    },
}


class WeatherClientError(Exception):
    """Raised when the weather client cannot fetch or parse weather data."""


def fetch_current_weather(city: str) -> dict[str, Any]:
    if city not in CITIES:
        raise WeatherClientError(f"Unsupported city: {city}")

    city_info = CITIES[city]

    params = {
        "latitude": city_info["latitude"],
        "longitude": city_info["longitude"],
        "current": [
            "temperature_2m",
            "apparent_temperature",
            "precipitation",
            "wind_speed_10m",
            "weather_code",
        ],
        "wind_speed_unit": "kmh",
        "timezone": "auto",
    }

    try:
        response = httpx.get(OPEN_METEO_URL, params=params, timeout=10.0)
        response.raise_for_status()
        data = response.json()
    except httpx.HTTPError as exc:
        raise WeatherClientError(f"Failed to fetch weather for {city}: {exc}") from exc

    current = data.get("current")
    if not current:
        raise WeatherClientError(f"Missing current weather data for {city}")

    try:
        reading_time = datetime.fromisoformat(current["time"])
    except (KeyError, ValueError) as exc:
        raise WeatherClientError(f"Invalid reading time for {city}") from exc

    required_fields = [
        "temperature_2m",
        "apparent_temperature",
        "precipitation",
        "wind_speed_10m",
        "weather_code",
    ]

    missing_fields = [field for field in required_fields if field not in current]
    if missing_fields:
        raise WeatherClientError(
            f"Missing weather fields for {city}: {', '.join(missing_fields)}"
        )

    return {
        "city": city,
        "latitude": city_info["latitude"],
        "longitude": city_info["longitude"],
        "reading_time": reading_time,
        "temperature_2m": float(current["temperature_2m"]),
        "apparent_temperature": float(current["apparent_temperature"]),
        "precipitation": float(current["precipitation"]),
        "wind_speed_10m": float(current["wind_speed_10m"]),
        "weather_code": int(current["weather_code"]),
    }


def fetch_all_cities_weather() -> list[dict[str, Any]]:
    readings = []

    for city in CITIES:
        readings.append(fetch_current_weather(city))

    return readings