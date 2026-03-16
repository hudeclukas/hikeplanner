"""API endpoint tests."""

from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_health() -> None:
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_plan_trip() -> None:
    payload = {
        "start": {"longitude": 14.4, "latitude": 50.07},
        "end": {"longitude": 16.6, "latitude": 49.17},
        "trip_type": "one_way",
        "waypoints": [],
        "day_constraints": {
            "min_distance_km": 10,
            "max_distance_km": 25,
            "min_duration_hours": 4,
            "max_duration_hours": 10,
            "min_elevation_gain_m": 200,
            "max_elevation_gain_m": 1200,
        },
        "expected_days": 3,
        "include_food_pois": False,
    }
    r = client.post("/trips/plan", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "id" in data
    assert data["status"] in ("completed", "no_route")
    assert "routes" in data
    assert "segments" in data
    assert "pois" in data


def test_get_trip_not_found() -> None:
    r = client.get("/trips/nonexistent-id")
    assert r.status_code == 404


def test_get_trip_after_plan() -> None:
    payload = {
        "start": {"longitude": 14.4, "latitude": 50.07},
        "end": {"longitude": 16.6, "latitude": 49.17},
        "trip_type": "one_way",
        "waypoints": [],
        "day_constraints": {
            "min_distance_km": 10,
            "max_distance_km": 25,
            "min_duration_hours": 4,
            "max_duration_hours": 10,
            "min_elevation_gain_m": 200,
            "max_elevation_gain_m": 1200,
        },
        "expected_days": 3,
        "include_food_pois": False,
    }
    plan_r = client.post("/trips/plan", json=payload)
    assert plan_r.status_code == 200
    trip_id = plan_r.json()["id"]
    get_r = client.get(f"/trips/{trip_id}")
    assert get_r.status_code == 200
    assert get_r.json()["id"] == trip_id
