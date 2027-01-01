
from fastapi.testclient import TestClient

from backend.api.main import app


client = TestClient(app)


def test_overview_endpoint():
    response = client.get("/api/v1/analytics/overview")

    assert response.status_code == 200

    data = response.json()

    assert data["total_events"] == 120
    assert data["total_developers"] == 5
    assert data["total_sources"] == 4


def test_developers_endpoint():
    response = client.get("/api/v1/analytics/developers")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 5
    assert data[0]["actor_id"] == "developer_1"
    assert data[0]["total_events"] == 24


def test_sources_endpoint():
    response = client.get("/api/v1/analytics/sources")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 20


def test_context_switches_endpoint():
    response = client.get("/api/v1/analytics/context-switches")

    assert response.status_code == 200

    data = response.json()

    assert "by_developer" in data
    assert "source_transitions" in data
    assert "daily_trend" in data


def test_focus_sessions_endpoint():
    response = client.get("/api/v1/analytics/focus-sessions")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 5
    assert data[0]["total_focus_sessions"] == 6


def test_focus_sessions_custom_threshold():
    response = client.get(
        "/api/v1/analytics/focus-sessions",
        params={"inactivity_threshold_seconds": 900},
    )

    assert response.status_code == 200


def test_focus_sessions_invalid_threshold():
    response = client.get(
        "/api/v1/analytics/focus-sessions",
        params={"inactivity_threshold_seconds": 0},
    )

    assert response.status_code == 422


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    data = response.json()

    assert data["status"] == "healthy"
    assert "service" in data
    assert "environment" in data