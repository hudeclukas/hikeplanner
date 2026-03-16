"""Trip planning API routes."""

from fastapi import APIRouter, HTTPException

from api.models import TripPlanRequest, TripPlanResult
from api.planner import plan_trip
from api.storage import get_result, save_result

router = APIRouter(prefix="/trips", tags=["trips"])


@router.post("/plan", response_model=TripPlanResult)
def create_plan(request: TripPlanRequest) -> TripPlanResult:
    """Submit a planning request."""
    result = plan_trip(request)
    save_result(result)
    return result


@router.get("/{trip_id}", response_model=TripPlanResult)
def get_trip(trip_id: str) -> TripPlanResult:
    """Fetch trip result by ID."""
    result = get_result(trip_id)
    if not result:
        raise HTTPException(status_code=404, detail="Trip not found")
    return result
