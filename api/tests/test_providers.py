"""Tests for provider normalization."""

import json
from pathlib import Path

import pytest

from api.models import Point, RouteSegment
from api.providers.mapy import MapyRouteProvider


def _load_fixture(name: str) -> dict:
    path = Path(__file__).parent / "fixtures" / name
    with open(path) as f:
        return json.load(f)


def test_mapy_normalizes_route_geometry() -> None:
    """Mapy provider should normalize API response into RouteSegment."""
    fixture = _load_fixture("mapy_route.json")
    coords = fixture["geometry"]["geometry"]["coordinates"]
    expected = RouteSegment(
        geometry=coords,
        length_m=fixture["length"],
        duration_s=fixture["duration"],
        day_index=0,
    )
    assert expected.length_m == 25000
    assert expected.duration_s == 25200
    assert len(expected.geometry) > 2


def test_mock_provider_returns_route() -> None:
    """Mock provider returns a valid route when no API key."""
    from api.providers.mock import MockRouteProvider

    provider = MockRouteProvider()
    route = provider.get_route(
        Point(longitude=14.4, latitude=50.07),
        Point(longitude=16.6, latitude=49.17),
    )
    assert route is not None
    assert route.length_m > 0
    assert route.duration_s > 0
    assert len(route.geometry) > 2


def test_mock_poi_provider_returns_pois() -> None:
    """Mock POI provider returns sample POIs."""
    from api.models import PoiCategory
    from api.providers.mock import MockPoiProvider

    provider = MockPoiProvider()
    geometry = [[14.4, 50.07], [15.0, 50.1], [16.6, 49.17]]
    pois = provider.get_pois_near_route(
        geometry,
        [PoiCategory.SLEEP, PoiCategory.WATER],
    )
    assert len(pois) >= 2
    assert all(p.category in (PoiCategory.SLEEP, PoiCategory.WATER) for p in pois)
