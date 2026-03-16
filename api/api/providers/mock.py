"""Mock provider for local development when Mapy API key is not set."""

from api.models import Poi, PoiCategory, Point, RouteSegment
from api.providers.base import PoiProvider, RouteProvider


class MockRouteProvider(RouteProvider):
    """Returns a sample route for testing without API key."""

    def get_route(
        self,
        start: Point,
        end: Point,
        waypoints: list[Point] | None = None,
        route_type: str = "foot_hiking",
    ) -> RouteSegment | None:
        """Return a sample route between start and end for testing."""
        # Interpolate points for realistic day-splitting
        n = 50
        coords: list[list[float]] = []
        for i in range(n + 1):
            t = i / n
            lon = start.longitude + t * (end.longitude - start.longitude)
            lat = start.latitude + t * (end.latitude - start.latitude)
            coords.append([lon, lat])
        return RouteSegment(
            geometry=coords,
            length_m=25000,
            duration_s=25200,
            day_index=0,
        )


class MockPoiProvider(PoiProvider):
    """Returns sample POIs for testing."""

    def get_pois_near_route(
        self,
        geometry: list[list[float]],
        categories: list[PoiCategory],
        max_distance_m: float = 500,
    ) -> list[Poi]:
        """Return a few sample POIs along the route."""
        pois: list[Poi] = []
        for i, cat in enumerate(categories):
            if geometry:
                mid = len(geometry) // 2
                lon = geometry[mid][0] if mid < len(geometry) else geometry[0][0]
                lat = geometry[mid][1] if mid < len(geometry) else geometry[0][1]
                pois.append(
                    Poi(
                        id=f"mock-{cat.value}-{i}",
                        category=cat,
                        name=f"Sample {cat.value}",
                        point=Point(longitude=lon, latitude=lat),
                        distance_from_route_m=100,
                    )
                )
        return pois
