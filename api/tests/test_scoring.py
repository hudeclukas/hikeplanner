"""Tests for route scoring."""

from api.models import Poi, PoiCategory, Point, RouteSegment
from api.scoring import score_route


def test_score_route_basic() -> None:
    segs = [
        RouteSegment(geometry=[[0, 0], [1, 1]], length_m=10000, duration_s=7200),
    ]
    pois: list[Poi] = []
    assert score_route(segs, pois) == 1.0


def test_score_route_with_pois() -> None:
    segs = [
        RouteSegment(geometry=[[0, 0], [1, 1]], length_m=10000, duration_s=7200),
    ]
    pois = [
        Poi(
            id="1",
            category=PoiCategory.SLEEP,
            name="Hut",
            point=Point(longitude=0.5, latitude=0.5),
        ),
        Poi(
            id="2",
            category=PoiCategory.WATER,
            name="Spring",
            point=Point(longitude=0.6, latitude=0.6),
        ),
    ]
    s = score_route(segs, pois)
    assert s > 1.0
    assert s < 3.0
