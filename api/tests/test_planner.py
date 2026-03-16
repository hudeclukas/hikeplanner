"""Tests for planning service."""

import pytest

from api.models import (
    DayConstraints,
    Point,
    TripPlanRequest,
    TripType,
)
from api.planner import plan_trip
from api.providers.mock import MockPoiProvider, MockRouteProvider


def _default_constraints() -> DayConstraints:
    return DayConstraints(
        min_distance_km=5,
        max_distance_km=30,
        min_duration_hours=2,
        max_duration_hours=12,
        min_elevation_gain_m=0,
        max_elevation_gain_m=2000,
    )


def test_plan_one_way_trip() -> None:
    """One-way trip should return completed result with route and segments."""
    request = TripPlanRequest(
        start=Point(longitude=14.4, latitude=50.07),
        end=Point(longitude=16.6, latitude=49.17),
        trip_type=TripType.ONE_WAY,
        waypoints=[],
        day_constraints=_default_constraints(),
        expected_days=3,
        include_food_pois=False,
    )
    result = plan_trip(
        request,
        route_provider=MockRouteProvider(),
        poi_provider=MockPoiProvider(),
    )
    assert result.status == "completed"
    assert len(result.routes) == 1
    assert len(result.segments) >= 1
    assert result.score is not None


def test_plan_round_trip() -> None:
    """Round-trip should return completed result."""
    request = TripPlanRequest(
        start=Point(longitude=14.4, latitude=50.07),
        end=Point(longitude=14.4, latitude=50.07),
        trip_type=TripType.ROUND_TRIP,
        waypoints=[Point(longitude=15.0, latitude=50.2)],
        day_constraints=_default_constraints(),
        expected_days=2,
        include_food_pois=False,
    )
    result = plan_trip(
        request,
        route_provider=MockRouteProvider(),
        poi_provider=MockPoiProvider(),
    )
    assert result.status == "completed"
    assert len(result.routes) == 1
    assert len(result.segments) >= 1


def test_plan_fails_on_invalid_constraints() -> None:
    """Invalid constraints should return failed status."""
    request = TripPlanRequest(
        start=Point(longitude=14.4, latitude=50.07),
        end=Point(longitude=16.6, latitude=49.17),
        trip_type=TripType.ONE_WAY,
        waypoints=[],
        day_constraints=DayConstraints(
            min_distance_km=50,
            max_distance_km=25,
            min_duration_hours=4,
            max_duration_hours=10,
            min_elevation_gain_m=200,
            max_elevation_gain_m=1200,
        ),
        expected_days=3,
        include_food_pois=False,
    )
    result = plan_trip(request)
    assert result.status == "failed"
    assert len(result.routes) == 0
