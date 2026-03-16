/** DTOs matching backend API models */

export type PoiCategory = "sleep" | "water" | "food";

export type TripType = "one_way" | "round_trip";

export interface Point {
  longitude: number;
  latitude: number;
}

export interface DayConstraints {
  min_distance_km: number;
  max_distance_km: number;
  min_duration_hours: number;
  max_duration_hours: number;
  min_elevation_gain_m: number;
  max_elevation_gain_m: number;
}

export interface TripPlanRequest {
  start: Point;
  end: Point;
  trip_type: TripType;
  waypoints: Point[];
  day_constraints: DayConstraints;
  expected_days: number;
  include_food_pois: boolean;
}

export interface RouteSegment {
  geometry: number[][];
  length_m: number;
  duration_s: number;
  elevation_gain_m?: number;
  elevation_loss_m?: number;
  day_index: number;
}

export interface Poi {
  id: string;
  category: PoiCategory;
  name: string | null;
  point: Point;
  distance_from_route_m: number;
}

export interface TripPlanResult {
  id: string;
  status: string;
  request: TripPlanRequest;
  routes: Array<{
    geometry: number[][];
    length_m: number;
    duration_s: number;
  }>;
  segments: RouteSegment[];
  pois: Poi[];
  score: number | null;
}
