import sqlite3
from pathlib import Path


DATABASE_PATH = Path("data/watchagent.db")


def connect():
    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"Database not found at {DATABASE_PATH}. Run the poller first."
        )

    return sqlite3.connect(DATABASE_PATH)


def count_rows():
    with connect() as connection:
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM weather_readings")
        readings_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM notable_events")
        events_count = cursor.fetchone()[0]

        return {
            "weather_readings": readings_count,
            "notable_events": events_count,
        }


def latest_readings(limit=10):
    with connect() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT city, reading_time, temperature_2m, apparent_temperature,
                   precipitation, wind_speed_10m, weather_code
            FROM weather_readings
            ORDER BY reading_time DESC, city ASC
            LIMIT ?
            """,
            (limit,),
        )

        rows = cursor.fetchall()

        return [
            {
                "city": row[0],
                "reading_time": row[1],
                "temperature_2m": row[2],
                "apparent_temperature": row[3],
                "precipitation": row[4],
                "wind_speed_10m": row[5],
                "weather_code": row[6],
            }
            for row in rows
        ]


def latest_events(limit=10):
    with connect() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT city, event_type, severity, message, reason, reading_time
            FROM notable_events
            ORDER BY reading_time DESC, city ASC
            LIMIT ?
            """,
            (limit,),
        )

        rows = cursor.fetchall()

        return [
            {
                "city": row[0],
                "event_type": row[1],
                "severity": row[2],
                "message": row[3],
                "reason": row[4],
                "reading_time": row[5],
            }
            for row in rows
        ]


if __name__ == "__main__":
    print("WatchAgent Weather Data Summary")
    print(count_rows())
    print()
    print("Latest readings:")
    for reading in latest_readings():
        print(reading)
    print()
    print("Latest events:")
    for event in latest_events():
        print(event)