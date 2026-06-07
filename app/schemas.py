from datetime import datetime

from pydantic import BaseModel, ConfigDict


class WeatherReadingResponse(BaseModel):
    id: int
    city: str
    latitude: float
    longitude: float
    reading_time: datetime
    temperature_2m: float
    apparent_temperature: float
    precipitation: float
    wind_speed_10m: float
    weather_code: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class NotableEventResponse(BaseModel):
    id: int
    city: str
    event_type: str
    severity: str
    message: str
    reason: str
    reading_time: datetime
    temperature_2m: float | None
    apparent_temperature: float | None
    precipitation: float | None
    wind_speed_10m: float | None
    weather_code: int | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)