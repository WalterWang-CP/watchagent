from datetime import datetime

from pydantic import BaseModel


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

    class Config:
        from_attributes = True