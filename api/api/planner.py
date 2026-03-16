"""Planning service: orchestrates route search and itinerary generation."""

import uuid
from typing import Any

from api.constraints import segment_fits_day, validate_constraints
from api.models import (
    DayConstraints,
    Poi,
    PoiCategory,
    Point,
    RouteSegment,
    TripPlanRequest,
    TripPlanResult,
)
from api.providers import MapyPoiProvider, MapyRouteProvider
from api.scoring import score_route


def _split_route_into_days(
    segment: RouteSegment,
    constraints: DayConstraints,
    expected_days: int,
) -> list[RouteSegment]:
    """Split a single route segment into daily legs. Simple heuristic: equal split by distance."""
    coords = segment.geometry
    if not coords or len(coords) < 2:
        return [segment] if segment.length_m > 0 else []

    total_m = segment.length_m
    total_s = segment.duration_s
    n = min(expected_days, max(1, len(coords) // 2))
    target_per_day_m = total_m / n
    target_per_day_s = total_s / n

    segments: list[RouteSegment] = []
    acc_m = 0
    acc_s = 0
    start_idx = 0

    for i in range(1, len(coords)):
        # Approximate distance (simplified; real impl would use Shapely)
        dx = (coords[i][0] - coords[i - 1][0]) * 111320 * 0.7  # rough m
        dy = (coords[i][1] - coords[i - 1][1]) * 110540 * 0.7
        seg_m = (dx**2 + dy**2) ** 0.5
        seg_s = seg_m / (segment.length_m / segment.duration_s) if segment.duration_s else 0

        acc_m += seg_m
        acc_s += seg_s

        if acc_m >= target_per_day_m or i == len(coords) - 1:
            day_coords = coords[start_idx : i + 1]
            day_seg = RouteSegment(
                geometry=day_coords,
                length_m=int(acc_m),
                duration_s=int(acc_s),
                day_index=len(segments),
            )
            if segment_fits_day(day_seg, constraints) or len(segments) == n - 1:
                segments.append(day_seg)
                start_idx = i
                acc_m = 0
                acc_s = 0
            if len(segments) >= n:
                break

    if segments:
        return segments
    return [segment]


def plan_trip(
    request: TripPlanRequest,
    route_provider: MapyRouteProvider | None = None,
    poi_provider: MapyPoiProvider | None = None,
) -> TripPlanResult:
    """Plan a trip for the given request."""
    errors = validate_constraints(request.day_constraints)
    if errors:
        return TripPlanResult(
            id=str(uuid.uuid4()),
            status="failed",
            request=request,
            routes=[],
            segments=[],
            pois=[],
        )

    route_provider = route_provider or MapyRouteProvider()
    poi_provider = poi_provider or MapyPoiProvider()

    segments: list[RouteSegment] = []
    pois: list[Poi] = []
    routes: list[dict[str, Any]] = []

    if request.trip_type.value == "one_way":
        route = route_provider.get_route(
            request.start,
            request.end,
            waypoints=request.waypoints or None,
        )
        if not route:
            return TripPlanResult(
                id=str(uuid.uuid4()),
                status="no_route",
                request=request,
                routes=[],
                segments=[],
                pois=[],
            )
        routes.append(
            {
                "geometry": route.geometry,
                "length_m": route.length_m,
                "duration_s": route.duration_s,
            }
        )
        day_segs = _split_route_into_days(
            route,
            request.day_constraints,
            request.expected_days,
        )
        segments = day_segs
        categories = [PoiCategory.SLEEP, PoiCategory.WATER]
        if request.include_food_pois:
            categories.append(PoiCategory.FOOD)
        pois = poi_provider.get_pois_near_route(
            route.geometry,
            categories,
        )
    else:
        # Round-trip: route from start via waypoints back to start
        route = route_provider.get_route(
            request.start,
            request.start,
            waypoints=request.waypoints or None,
        )
        if not route:
            return TripPlanResult(
                id=str(uuid.uuid4()),
                status="no_route",
                request=request,
                routes=[],
                segments=[],
                pois=[],
            )
        routes.append(
            {
                "geometry": route.geometry,
                "length_m": route.length_m,
                "duration_s": route.duration_s,
            }
        )
        day_segs = _split_route_into_days(
            route,
            request.day_constraints,
            request.expected_days,
        )
        segments = day_segs
        categories = [PoiCategory.SLEEP, PoiCategory.WATER]
        if request.include_food_pois:
            categories.append(PoiCategory.FOOD)
        pois = poi_provider.get_pois_near_route(
            route.geometry,
            categories,
        )

    result_id = str(uuid.uuid4())
    score = score_route(segments, pois) if segments else None

    return TripPlanResult(
        id=result_id,
        status="completed",
        request=request,
        routes=routes,
        segments=segments,
        pois=pois,
        score=score,
    )
