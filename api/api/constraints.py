"""Constraint validation for day splits and feasibility."""

from api.models import DayConstraints, RouteSegment


def validate_constraints(constraints: DayConstraints) -> list[str]:
    """Validate that constraints are internally consistent."""
    errors: list[str] = []
    if constraints.min_distance_km > constraints.max_distance_km:
        errors.append("min_distance_km must be <= max_distance_km")
    if constraints.min_duration_hours > constraints.max_duration_hours:
        errors.append("min_duration_hours must be <= max_duration_hours")
    if constraints.min_elevation_gain_m > constraints.max_elevation_gain_m:
        errors.append("min_elevation_gain_m must be <= max_elevation_gain_m")
    return errors


def segment_fits_day(segment: RouteSegment, constraints: DayConstraints) -> bool:
    """Check if a segment fits within day constraints."""
    length_km = segment.length_m / 1000
    duration_h = segment.duration_s / 3600
    if length_km < constraints.min_distance_km or length_km > constraints.max_distance_km:
        return False
    if duration_h < constraints.min_duration_hours or duration_h > constraints.max_duration_hours:
        return False
    if (
        segment.elevation_gain_m < constraints.min_elevation_gain_m
        or segment.elevation_gain_m > constraints.max_elevation_gain_m
    ):
        return False
    return True
