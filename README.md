# WatchAgent: Weather Monitor & AI Assistant

WatchAgent is a Python 3.13 FastAPI service that monitors current weather conditions for Ottawa, Toronto, and Vancouver using the Open-Meteo API.

The system stores weather readings in SQLite, avoids duplicate readings, detects notable weather events, and exposes the stored data through HTTP API endpoints.

## Features

- Polls current weather data from Open-Meteo

- Monitors Ottawa, Toronto, and Vancouver

- Stores weather readings in SQLite

- Prevents duplicate readings for the same city and timestamp

- Detects notable weather events

- Exposes REST API endpoints with FastAPI

- Runs locally or through Docker Compose

- Includes unit tests for event detection, deduplication, and API shape

- Includes GitHub Actions CI

- Includes Cursor rules, agent, and skill configuration

## Monitored Cities

| City | Latitude | Longitude |

|---|---:|---:|

| Ottawa | 45.42 | -75.69 |

| Toronto | 43.70 | -79.42 |

| Vancouver | 49.25 | -123.12 |

## Architecture

```text

+------------------+

|  Open-Meteo API  |

+--------+---------+

         |

         v

+------------------+

| Weather Client   |

| weather_[client.py](http://client.py)|

+--------+---------+

         |

         v

+------------------+

| Poller Service   |

| [poller.py](http://poller.py)        |

+--------+---------+

         |

         v

+------------------+

| Deduplication    |

| city + timestamp |

+--------+---------+

         |

         v

+------------------+

| SQLite Database  |

| weather_readings |

| notable_events   |

+--------+---------+

         |

         v

+------------------+

| Event Detector   |

| event_[detector.py](http://detector.py)|

+--------+---------+

         |

         v

+------------------+

| FastAPI API      |

| /health          |

| /readings        |

| /events          |

+------------------+