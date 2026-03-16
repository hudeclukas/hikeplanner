"""Tests for constraint validation."""

import pytest

from api.constraints import segment_fits_day, validate_constraints
from api.models import DayConstraints, RouteSegment


def test_validate_constraints_valid() -> None:
    c = DayConstraints(
        min_distance_km=10,
        max_distance_km=25,
        min_duration_hours=4,
        max_duration_hours=10,
        min_elevation_gain_m=200,
        max_elevation_gain_m=1200,
    )
    assert validate_constraints(c) == []


def test_validate_constraints_invalid_distance() -> None:
    c = DayConstraints(
        min_distance_km=30,
        max_distance_km=25,
        min_duration_hours=4,
        max_duration_hours=10,
        min_elevation_gain_m=200,
        max_elevation_gain_m=1200,
    )
    errors = validate_constraints(c)
    assert len(errors) == 1
    assert "min_distance_km" in errors[0]


def test_validate_constraints_invalid_duration() -> None:
    c = DayConstraints(
        min_distance_km=10,
        max_distance_km=25,
        min_duration_hours=12,
        max_duration_hours=10,
        min_elevation_gain_m=200,
        max_elevation_gain_m=1200,
    )
    errors = validate_constraints(c)
    assert len(errors) == 1
    assert "min_duration_hours" in errors[0]


def test_validate_constraints_invalid_elevation() -> None:
    c = DayConstraints(
        min_distance_km=10,
        max_distance_km=25,
        min_duration_hours=4,
        max_duration_hours=10,
        min_elevation_gain_m=1500,
        max_elevation_gain_m=1200,
    )
    errors = validate_constraints(c)
    assert len(errors) == 1
    assert "min_elevation_gain_m" in errors[0]


def test_segment_fits_day_valid() -> None:
    c = DayConstraints(
        min_distance_km=10,
        max_distance_km=25,
        min_duration_hours=4,
        max_duration_hours=10,
        min_elevation_gain_m=200,
        max_elevation_gain_m=1200,
    )
    seg = RouteSegment(
        geometry=[[0, 0], [1, 1]],
        length_m=15000,
        duration_s=21600,
        elevation_gain_m=500,
    )
    assert segment_fits_day(seg, c) is True


def test_segment_fits_day_too_short() -> None:
    c = DayConstraints(
        min_distance_km=10,
        max_distance_km=25,
        min_duration_hours=4,
        max_duration_hours=10,
        min_elevation_gain_m=200,
        max_elevation_gain_m=1200,
    )
    seg = RouteSegment(
        geometry=[[0, 0], [1, 1]],
        length_m=5000,
        duration_s=7200,
        elevation_gain_m=500,
    )
    assert segment_fits_day(seg, c) is False


def test_segment_fits_day_too_long() -> None:
    c = DayConstraints(
        min_distance_km=10,
        max_distance_km=25,
        min_duration_hours=4,
        max_duration_hours=10,
        min_elevation_gain_m=200,
        max_elevation_gain_m=1200,
    )
    seg = RouteSegment(
        geometry=[[0, 0], [1, 1]],
        length_m=30000,
        duration_s=36000,
        elevation_gain_m=500,
    )
    assert segment_fits_day(seg, c) is False
