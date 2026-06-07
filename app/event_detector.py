from app.models import WeatherReading


def detect_events_for_reading(reading: WeatherReading) -> list[dict]:
    events = []

    if reading.precipitation >= 2.5:
        events.append(
            {
                "city": reading.city,
                "event_type": "heavy_precipitation",
                "severity": "medium",
                "message": f"Heavy precipitation detected in {reading.city}.",
                "reason": (
                    f"Precipitation was {reading.precipitation} mm. "
                    "The system marks precipitation at or above 2.5 mm as notable "
                    "because it may affect visibility, commuting, and outdoor conditions."
                ),
                "reading_time": reading.reading_time,
                "temperature_2m": reading.temperature_2m,
                "apparent_temperature": reading.apparent_temperature,
                "precipitation": reading.precipitation,
                "wind_speed_10m": reading.wind_speed_10m,
                "weather_code": reading.weather_code,
            }
        )

    if reading.wind_speed_10m >= 45:
        events.append(
            {
                "city": reading.city,
                "event_type": "strong_wind",
                "severity": "medium",
                "message": f"Strong wind detected in {reading.city}.",
                "reason": (
                    f"Wind speed was {reading.wind_speed_10m} km/h. "
                    "The system marks wind at or above 45 km/h as notable "
                    "because it may affect walking, cycling, driving, and outdoor safety."
                ),
                "reading_time": reading.reading_time,
                "temperature_2m": reading.temperature_2m,
                "apparent_temperature": reading.apparent_temperature,
                "precipitation": reading.precipitation,
                "wind_speed_10m": reading.wind_speed_10m,
                "weather_code": reading.weather_code,
            }
        )

    feels_like_gap = abs(reading.temperature_2m - reading.apparent_temperature)

    if feels_like_gap >= 8:
        events.append(
            {
                "city": reading.city,
                "event_type": "feels_like_gap",
                "severity": "low",
                "message": f"Large feels-like temperature gap detected in {reading.city}.",
                "reason": (
                    f"The actual temperature was {reading.temperature_2m}°C, but it felt like "
                    f"{reading.apparent_temperature}°C, a gap of {feels_like_gap:.1f}°C. "
                    "The system marks gaps at or above 8°C as notable because the experienced "
                    "weather may be meaningfully different from the measured temperature."
                ),
                "reading_time": reading.reading_time,
                "temperature_2m": reading.temperature_2m,
                "apparent_temperature": reading.apparent_temperature,
                "precipitation": reading.precipitation,
                "wind_speed_10m": reading.wind_speed_10m,
                "weather_code": reading.weather_code,
            }
        )

    return events