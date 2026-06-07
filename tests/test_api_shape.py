from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint_shape():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert "status" in data
    assert "readings_stored" in data
    assert "events_stored" in data
    assert data["status"] == "ok"
    assert isinstance(data["readings_stored"], int)
    assert isinstance(data["events_stored"], int)


def test_readings_endpoint_returns_list():
    response = client.get("/readings")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_readings_endpoint_accepts_city_and_limit_filters():
    response = client.get("/readings?city=Ottawa&limit=5")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_events_endpoint_returns_list():
    response = client.get("/events")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_events_endpoint_accepts_city_and_limit_filters():
    response = client.get("/events?city=Ottawa&limit=5")

    assert response.status_code == 200
    assert isinstance(response.json(), list)