"""Persistence for trip requests and results. In-memory for MVP."""

from api.models import TripPlanResult

_store: dict[str, TripPlanResult] = {}


def save_result(result: TripPlanResult) -> None:
    """Store a trip plan result."""
    _store[result.id] = result


def get_result(trip_id: str) -> TripPlanResult | None:
    """Retrieve a trip plan result by ID."""
    return _store.get(trip_id)
