"use client";

import { useState } from "react";
import type { DayConstraints, Point, TripType } from "@/types/trip";

interface TripFormProps {
  onSubmit: (data: {
    start: Point;
    end: Point;
    tripType: TripType;
    waypoints: Point[];
    dayConstraints: DayConstraints;
    expectedDays: number;
    includeFoodPois: boolean;
  }) => void;
  isLoading?: boolean;
}

const defaultConstraints: DayConstraints = {
  min_distance_km: 10,
  max_distance_km: 25,
  min_duration_hours: 4,
  max_duration_hours: 10,
  min_elevation_gain_m: 200,
  max_elevation_gain_m: 1200,
};

export function TripForm({ onSubmit, isLoading }: TripFormProps) {
  const [startLon, setStartLon] = useState("14.40");
  const [startLat, setStartLat] = useState("50.07");
  const [endLon, setEndLon] = useState("16.60");
  const [endLat, setEndLat] = useState("49.17");
  const [tripType, setTripType] = useState<TripType>("one_way");
  const [expectedDays, setExpectedDays] = useState(3);
  const [includeFoodPois, setIncludeFoodPois] = useState(false);
  const [constraints, setConstraints] = useState(defaultConstraints);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit({
      start: { longitude: parseFloat(startLon), latitude: parseFloat(startLat) },
      end: { longitude: parseFloat(endLon), latitude: parseFloat(endLat) },
      tripType,
      waypoints: [],
      dayConstraints: constraints,
      expectedDays,
      includeFoodPois,
    });
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4 rounded-lg border p-4">
      <h2 className="text-lg font-semibold">Plan a trip</h2>

      <div className="grid gap-4 sm:grid-cols-2">
        <div>
          <label className="block text-sm font-medium text-gray-700">
            Start (lon, lat)
          </label>
          <div className="mt-1 flex gap-2">
            <input
              type="number"
              step="any"
              value={startLon}
              onChange={(e) => setStartLon(e.target.value)}
              className="block w-full rounded border border-gray-300 px-3 py-2"
              required
            />
            <input
              type="number"
              step="any"
              value={startLat}
              onChange={(e) => setStartLat(e.target.value)}
              className="block w-full rounded border border-gray-300 px-3 py-2"
              required
            />
          </div>
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">
            End (lon, lat)
          </label>
          <div className="mt-1 flex gap-2">
            <input
              type="number"
              step="any"
              value={endLon}
              onChange={(e) => setEndLon(e.target.value)}
              className="block w-full rounded border border-gray-300 px-3 py-2"
              required
            />
            <input
              type="number"
              step="any"
              value={endLat}
              onChange={(e) => setEndLat(e.target.value)}
              className="block w-full rounded border border-gray-300 px-3 py-2"
              required
            />
          </div>
        </div>
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700">
          Trip type
        </label>
        <select
          value={tripType}
          onChange={(e) => setTripType(e.target.value as TripType)}
          className="mt-1 block w-full rounded border border-gray-300 px-3 py-2"
        >
          <option value="one_way">One-way</option>
          <option value="round_trip">Round trip</option>
        </select>
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700">
          Expected days
        </label>
        <input
          type="number"
          min={1}
          max={30}
          value={expectedDays}
          onChange={(e) => setExpectedDays(parseInt(e.target.value, 10))}
          className="mt-1 block w-full rounded border border-gray-300 px-3 py-2"
        />
      </div>

      <div className="space-y-2">
        <h3 className="text-sm font-medium text-gray-700">Day constraints</h3>
        <div className="grid gap-2 sm:grid-cols-3">
          <div>
            <label className="text-xs text-gray-500">Distance (km)</label>
            <div className="flex gap-1">
              <input
                type="number"
                step="0.5"
                value={constraints.min_distance_km}
                onChange={(e) =>
                  setConstraints((c) => ({
                    ...c,
                    min_distance_km: parseFloat(e.target.value),
                  }))
                }
                className="block w-full rounded border px-2 py-1 text-sm"
              />
              <span className="self-center">-</span>
              <input
                type="number"
                step="0.5"
                value={constraints.max_distance_km}
                onChange={(e) =>
                  setConstraints((c) => ({
                    ...c,
                    max_distance_km: parseFloat(e.target.value),
                  }))
                }
                className="block w-full rounded border px-2 py-1 text-sm"
              />
            </div>
          </div>
          <div>
            <label className="text-xs text-gray-500">Duration (h)</label>
            <div className="flex gap-1">
              <input
                type="number"
                step="0.5"
                value={constraints.min_duration_hours}
                onChange={(e) =>
                  setConstraints((c) => ({
                    ...c,
                    min_duration_hours: parseFloat(e.target.value),
                  }))
                }
                className="block w-full rounded border px-2 py-1 text-sm"
              />
              <span className="self-center">-</span>
              <input
                type="number"
                step="0.5"
                value={constraints.max_duration_hours}
                onChange={(e) =>
                  setConstraints((c) => ({
                    ...c,
                    max_duration_hours: parseFloat(e.target.value),
                  }))
                }
                className="block w-full rounded border px-2 py-1 text-sm"
              />
            </div>
          </div>
          <div>
            <label className="text-xs text-gray-500">Elevation gain (m)</label>
            <div className="flex gap-1">
              <input
                type="number"
                value={constraints.min_elevation_gain_m}
                onChange={(e) =>
                  setConstraints((c) => ({
                    ...c,
                    min_elevation_gain_m: parseFloat(e.target.value),
                  }))
                }
                className="block w-full rounded border px-2 py-1 text-sm"
              />
              <span className="self-center">-</span>
              <input
                type="number"
                value={constraints.max_elevation_gain_m}
                onChange={(e) =>
                  setConstraints((c) => ({
                    ...c,
                    max_elevation_gain_m: parseFloat(e.target.value),
                  }))
                }
                className="block w-full rounded border px-2 py-1 text-sm"
              />
            </div>
          </div>
        </div>
      </div>

      <div className="flex items-center gap-2">
        <input
          type="checkbox"
          id="food"
          checked={includeFoodPois}
          onChange={(e) => setIncludeFoodPois(e.target.checked)}
          className="rounded"
        />
        <label htmlFor="food" className="text-sm">
          Include food POIs
        </label>
      </div>

      <button
        type="submit"
        disabled={isLoading}
        className="w-full rounded bg-blue-600 px-4 py-2 font-medium text-white hover:bg-blue-700 disabled:opacity-50"
      >
        {isLoading ? "Planning…" : "Plan trip"}
      </button>
    </form>
  );
}
