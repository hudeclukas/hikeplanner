"use client";

import { useCallback } from "react";
import { Map, Source, Layer } from "@vis.gl/react-maplibre";
import type { Point } from "@/types/trip";

interface RouteMapProps {
  routes: Array<{ geometry: number[][] }>;
  pois: Array<{ category: string; point: Point; name: string | null }>;
  start?: Point;
  end?: Point;
  className?: string;
}

export function RouteMap({
  routes,
  pois,
  start,
  end,
  className = "",
}: RouteMapProps) {
  const routeGeojson =
    routes.length > 0
      ? {
          type: "FeatureCollection" as const,
          features: routes.map((r) => ({
            type: "Feature" as const,
            properties: {},
            geometry: {
              type: "LineString" as const,
              coordinates: r.geometry,
            },
          })),
        }
      : null;

  const poiGeojson =
    pois.length > 0
      ? {
          type: "FeatureCollection" as const,
          features: pois.map((p) => ({
            type: "Feature" as const,
            properties: { category: p.category, name: p.name },
            geometry: {
              type: "Point" as const,
              coordinates: [p.point.longitude, p.point.latitude] as [number, number],
            },
          })),
        }
      : null;

  const onLoad = useCallback((evt: { target: maplibregl.Map }) => {
    const map = evt.target;
    if (!routes.length && !start && !end) return;
    const allCoords: number[][] = [];
    routes.forEach((r) => allCoords.push(...r.geometry));
    if (start) allCoords.push([start.longitude, start.latitude]);
    if (end) allCoords.push([end.longitude, end.latitude]);
    if (allCoords.length === 0) return;
    let minLon = allCoords[0][0];
    let maxLon = allCoords[0][0];
    let minLat = allCoords[0][1];
    let maxLat = allCoords[0][1];
    allCoords.forEach(([lon, lat]) => {
      minLon = Math.min(minLon, lon);
      maxLon = Math.max(maxLon, lon);
      minLat = Math.min(minLat, lat);
      maxLat = Math.max(maxLat, lat);
    });
    const padding = 0.02;
    map.fitBounds(
      [
        [minLon - padding, minLat - padding],
        [maxLon + padding, maxLat + padding],
      ],
      { padding: 40, maxZoom: 14 }
    );
  }, [routes, start, end]);

  return (
    <div className={`relative h-80 w-full overflow-hidden rounded-lg ${className}`}>
      <Map
        mapStyle="https://demotiles.maplibre.org/style.json"
        initialViewState={{
          longitude: start?.longitude ?? 15,
          latitude: start?.latitude ?? 50,
          zoom: 6,
        }}
        style={{ width: "100%", height: "100%" }}
        onLoad={onLoad}
      >
        {routeGeojson && (
          <Source id="route" type="geojson" data={routeGeojson}>
            <Layer
              id="route-line"
              type="line"
              paint={{
                "line-color": "#2563eb",
                "line-width": 4,
              }}
            />
          </Source>
        )}
        {poiGeojson && (
          <Source id="pois" type="geojson" data={poiGeojson}>
            <Layer
              id="poi-circles"
              type="circle"
              paint={{
                "circle-radius": 8,
                "circle-color": "#16a34a",
              }}
            />
          </Source>
        )}
      </Map>
    </div>
  );
}
