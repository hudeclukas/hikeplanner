# Plan My Hike!

## Overview

This app is a tool to help me and my friends to plan a several days long hiking trip.

To find a route for a hike is not a problem even manually. The problem is when looking for a trip for several days, that should be done on foot, there are several conditions that should be met:
- The route should be somewhere between a minimum and maximum time in a day
- The route should be somewhere between a minimum and maximum distance in a day
- The routhe should be between a minimum and maximum elevation gain/loss in a day
- There should be places to sleep overnight, hotels, chalets, tourist houses, etc.
- There should be wells or springs for water on the road
- Optionally, there should be places to eat or buy food
- Optionally, the app should recommend amount of food/meals to take with based on known locations to buy food

## Features

- Select the starting end ending points of the trip
- The trip can be a round trip or a one-way trip
  - if it is round trip, the application should find possible routes acoording to other conditions and show them in a list and in a map
  - if it is a one-way trip, the application should find the shortest tuorist route and show it in a map
- automatically find POIs basesd on what the trip needs
- Show the route in a map
- Show the POIs along the route
- Add optioal waypoints to change the route and update the POIs
- Set the minimum and maximum time, distance, elevation gain/loss for a day
- Set the expected number of days the trip should take

## Tech stack

As the [mapy.com](https://github.com/mapycom/developer)contain the best tourist data in Europe, the app will use it to find the routes and POIs.

However, the backend contains **provider abstraction layer** to make it easy to switch to other map providers in the future.

- **Frontend**: `Next.js` + `React` + `TypeScript`
- **Backend**: `FastAPI`
- **Planning engine**: `Python` + `OR-Tools` + `Shapely` + `networkx`
- **Database**: `PostgreSQL` + `PostGIS`
- **Jobs/cache**: `Redis` + `RQ/Dramatiq`
- **Maps/data**: `mapycom` API behind a provider abstraction
- **Deploy**: `Docker Compose` locally, then `Vercel` + `Railway`/`Render` + `Supabase`/`Postgres`

## Architecture

- **web**: `Next.js` app for trip setup, results, and map interaction
- **api**: `FastAPI` app exposing trip-planning endpoints
- **worker**: background job processor for expensive route generation
- **db**: `PostgreSQL` + `PostGIS`
- **redis**: cache and job queue

Backend modules:
- **routing**: calls Mapy API, normalizes route results
- **pois**: fetch/store huts, water, food, sleep points
- **planner**: generate candidate itineraries and score them
- **constraints**: validate day distance, time, ascent/descent, overnight feasibility
- **scoring**: rank trips by quality, safety, scenic value, supply availability

## Rollout path

1. Local development with Docker Compose
2. Single-user or small-group MVP without auth
3. Public deployment with separate frontend, API, worker, and PostGIS database
4. Add accounts/sharing only if the product actually needs it
