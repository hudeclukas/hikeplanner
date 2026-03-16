"""Domain models and DTOs for the hike planner."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class PoiCategory(str, Enum):
    """POI category for trip planning."""

    SLEEP = "sleep"
    WATER = "water"
    FOOD = "food"


class TripType(str, Enum):
    """Type of trip."""

    ONE_WAY = "one_way"
    ROUND_TRIP = "round_trip"


class Point(BaseModel):
    """Geographic point (lon, lat)."""

    longitude: float = Field(..., ge=-180, le=180)
    latitude: float = Field(..., ge=-90, le=90)


class DayConstraints(BaseModel):
    """Per-day constraints for route splitting."""

    min_distance_km: float = Field(..., ge=0)
    max_distance_km: float = Field(..., ge=0)
    min_duration_hours: float = Field(..., ge=0)
    max_duration_hours: float = Field(..., ge=0)
    min_elevation_gain_m: float = Field(..., ge=0)
    max_elevation_gain_m: float = Field(..., ge=0)


class TripPlanRequest(BaseModel):
    """Request to plan a trip."""

    start: Point
    end: Point
    trip_type: TripType = TripType.ONE_WAY
    waypoints: list[Point] = Field(default_factory=list)
    day_constraints: DayConstraints
    expected_days: int = Field(..., ge=1, le=30)
    include_food_pois: bool = False


class RouteSegment(BaseModel):
    """Segment of a route (e.g. one day)."""

    geometry: list[list[float]] = Field(..., description="GeoJSON LineString coordinates")
    length_m: int
    duration_s: int
    elevation_gain_m: float = 0
    elevation_loss_m: float = 0
    day_index: int = 0


class Poi(BaseModel):
    """Point of interest along the route."""

    id: str
    category: PoiCategory
    name: str | None = None
    point: Point
    distance_from_route_m: float = 0
    metadata: dict[str, Any] = Field(default_factory=dict)


class RouteSummary(BaseModel):
    """Summary of a route."""

    length_m: int
    duration_s: int
    elevation_gain_m: float = 0
    elevation_loss_m: float = 0


class TripPlanResult(BaseModel):
    """Result of trip planning."""

    id: str
    status: str = "completed"
    request: TripPlanRequest
    routes: list[dict[str, Any]] = Field(
        default_factory=list,
        description="List of candidate routes (round-trip) or single route (one-way)",
    )
    segments: list[RouteSegment] = Field(
        default_factory=list,
        description="Route split into daily segments",
    )
    pois: list[Poi] = Field(default_factory=list)
    score: float | None = None
