"""Mapy.com API provider implementation."""

import os
from typing import Any

import httpx

from api.models import Poi, PoiCategory, Point, RouteSegment
from api.providers.base import PoiProvider, RouteProvider

MAPY_BASE = "https://api.mapy.com"
MAPY_ROUTE_TYPE = "foot_hiking"


class MapyRouteProvider(RouteProvider):
    """Mapy.com routing API implementation."""

    def __init__(self, api_key: str | None = None) -> None:
        self._api_key = api_key or os.environ.get("MAPY_API_KEY", "")

    def get_route(
        self,
        start: Point,
        end: Point,
        waypoints: list[Point] | None = None,
        route_type: str = MAPY_ROUTE_TYPE,
    ) -> RouteSegment | None:
        """Fetch route from Mapy API. Falls back to mock when no API key."""
        if not self._api_key:
            from api.providers.mock import MockRouteProvider

            return MockRouteProvider().get_route(start, end, waypoints, route_type)

        params: dict[str, Any] = {
            "start": f"{start.longitude},{start.latitude}",
            "end": f"{end.longitude},{end.latitude}",
            "routeType": route_type,
            "format": "geojson",
        }
        if waypoints:
            params["waypoints"] = [
                f"{p.longitude},{p.latitude}" for p in waypoints
            ]

        with httpx.Client(timeout=30) as client:
            resp = client.get(
                f"{MAPY_BASE}/v1/routing/route",
                params=params,
                headers={"X-Mapy-Api-Key": self._api_key},
            )
            if resp.status_code != 200:
                return None

        data = resp.json()
        geometry = data.get("geometry", {})
        coords = geometry.get("geometry", {}).get("coordinates", [])
        if not coords:
            return None

        return RouteSegment(
            geometry=coords,
            length_m=data.get("length", 0),
            duration_s=data.get("duration", 0),
            day_index=0,
        )


class MapyPoiProvider(PoiProvider):
    """Mapy.com POI provider. Uses geocode/search for now; can be extended."""

    def __init__(self, api_key: str | None = None) -> None:
        self._api_key = api_key or os.environ.get("MAPY_API_KEY", "")

    def get_pois_near_route(
        self,
        geometry: list[list[float]],
        categories: list[PoiCategory],
        max_distance_m: float = 500,
    ) -> list[Poi]:
        """Fetch POIs near route. Falls back to mock when no API key."""
        if not self._api_key:
            from api.providers.mock import MockPoiProvider

            return MockPoiProvider().get_pois_near_route(
                geometry, categories, max_distance_m
            )
        # Mapy geocode/search can find places; full POI along-route would need
        # their specific POI API if available. For MVP we return empty and
        # can enrich later.
        return []
