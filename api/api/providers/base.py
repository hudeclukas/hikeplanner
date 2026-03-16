"""Provider interfaces for routing and POIs."""

from abc import ABC, abstractmethod

from api.models import Poi, PoiCategory, Point, RouteSegment


class RouteProvider(ABC):
    """Abstract interface for route providers."""

    @abstractmethod
    def get_route(
        self,
        start: Point,
        end: Point,
        waypoints: list[Point] | None = None,
        route_type: str = "foot_hiking",
    ) -> RouteSegment | None:
        """Fetch a route between start and end, optionally via waypoints."""
        ...


class PoiProvider(ABC):
    """Abstract interface for POI providers."""

    @abstractmethod
    def get_pois_near_route(
        self,
        geometry: list[list[float]],
        categories: list[PoiCategory],
        max_distance_m: float = 500,
    ) -> list[Poi]:
        """Fetch POIs near the route geometry."""
        ...
