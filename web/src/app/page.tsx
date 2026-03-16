"use client";

import { useState } from "react";
import { TripForm } from "@/components/TripForm";
import { RouteMap } from "@/components/RouteMap";
import { planTrip } from "@/lib/api";
import type { TripPlanResult, TripPlanRequest } from "@/types/trip";

export default function Home() {
  const [result, setResult] = useState<TripPlanResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = async (data: {
    start: { longitude: number; latitude: number };
    end: { longitude: number; latitude: number };
    tripType: "one_way" | "round_trip";
    waypoints: { longitude: number; latitude: number }[];
    dayConstraints: TripPlanRequest["day_constraints"];
    expectedDays: number;
    includeFoodPois: boolean;
  }) => {
    setError(null);
    setIsLoading(true);
    try {
      const res = await planTrip({
        start: data.start,
        end: data.end,
        trip_type: data.tripType,
        waypoints: data.waypoints,
        day_constraints: data.dayConstraints,
        expected_days: data.expectedDays,
        include_food_pois: data.includeFoodPois,
      });
      setResult(res);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Planning failed");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <main className="min-h-screen p-4 md:p-8">
      <h1 className="text-2xl font-bold">Plan My Hike!</h1>
      <p className="mt-1 text-gray-600">
        Plan multi-day hiking trips with routes and POIs.
      </p>

      <div className="mt-6 grid gap-6 lg:grid-cols-2">
        <div>
          <TripForm onSubmit={handleSubmit} isLoading={isLoading} />
          {error && (
            <div className="mt-4 rounded border border-red-200 bg-red-50 p-3 text-red-700">
              {error}
            </div>
          )}
        </div>

        <div className="space-y-4">
          {result && (
            <>
              <RouteMap
                routes={result.routes}
                pois={result.pois}
                start={result.request.start}
                end={result.request.end}
              />
              <div className="rounded-lg border p-4">
                <h3 className="font-semibold">Result</h3>
                <p className="mt-1 text-sm text-gray-600">
                  Status: {result.status}
                  {result.score != null && ` • Score: ${result.score.toFixed(1)}`}
                </p>
                {result.segments.length > 0 && (
                  <div className="mt-3 space-y-2">
                    <h4 className="text-sm font-medium">Day-by-day</h4>
                    {result.segments.map((seg, i) => (
                      <div
                        key={i}
                        className="rounded bg-gray-50 px-3 py-2 text-sm"
                      >
                        Day {seg.day_index + 1}: {(seg.length_m / 1000).toFixed(1)}{" "}
                        km, {(seg.duration_s / 3600).toFixed(1)} h
                      </div>
                    ))}
                  </div>
                )}
                {result.pois.length > 0 && (
                  <div className="mt-3">
                    <h4 className="text-sm font-medium">POIs</h4>
                    <ul className="mt-1 text-sm text-gray-600">
                      {result.pois.map((p) => (
                        <li key={p.id}>
                          {p.category}: {p.name || "—"}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            </>
          )}
          {!result && !error && (
            <div className="rounded-lg border border-dashed p-8 text-center text-gray-500">
              Submit a trip plan to see the route and results here.
            </div>
          )}
        </div>
      </div>
    </main>
  );
}
