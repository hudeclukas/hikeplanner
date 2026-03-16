import type { TripPlanRequest, TripPlanResult } from "@/types/trip";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export async function planTrip(request: TripPlanRequest): Promise<TripPlanResult> {
  const res = await fetch(`${API_URL}/trips/plan`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(request),
  });
  if (!res.ok) {
    const err = await res.text();
    throw new Error(err || `HTTP ${res.status}`);
  }
  return res.json();
}

export async function getTrip(id: string): Promise<TripPlanResult> {
  const res = await fetch(`${API_URL}/trips/${id}`);
  if (!res.ok) {
    if (res.status === 404) throw new Error("Trip not found");
    throw new Error(`HTTP ${res.status}`);
  }
  return res.json();
}
