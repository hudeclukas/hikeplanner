"""Scoring and ranking of candidate routes."""

from api.models import Poi, RouteSegment


def score_route(
    segments: list[RouteSegment],
    pois: list[Poi],
    has_sleep: bool = True,
    has_water: bool = True,
) -> float:
    """Score a route by feasibility and POI coverage. Higher is better."""
    score = 1.0
    if has_sleep:
        sleep_count = sum(1 for p in pois if p.category.value == "sleep")
        score += min(sleep_count, 5) * 0.2
    if has_water:
        water_count = sum(1 for p in pois if p.category.value == "water")
        score += min(water_count, 5) * 0.15
    return score
