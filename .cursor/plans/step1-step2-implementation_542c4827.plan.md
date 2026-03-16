---
name: step1-step2-implementation
overview: Implement the greenfield foundation for local Docker-based development and a first no-auth MVP of the hiking planner, based on the stack and rollout path defined in the README.
todos:
  - id: bootstrap-monorepo
    content: Define the greenfield monorepo structure and baseline tooling for web, api, infra, and docs.
    status: completed
  - id: local-compose
    content: Plan the Docker Compose environment with Next.js, FastAPI, PostGIS, Redis, and optional worker containers.
    status: completed
  - id: backend-domain
    content: Design backend modules, provider abstractions, normalized DTOs, and the minimal API surface for trip planning.
    status: completed
  - id: planner-mvp
    content: Sequence the first planning algorithm from one-way trips to round-trip candidate generation with constraint validation and POI enrichment.
    status: completed
  - id: frontend-mvp
    content: Plan the MVP web UI for trip setup, map interaction, route results, and day-by-day route details.
    status: completed
  - id: testing-fixtures
    content: Define test coverage around constraint logic, provider normalization, and fixture-based integration tests.
    status: completed
isProject: false
---

# Step 1 and 2 Implementation Plan

## Scope

Implement only rollout steps `1` and `2` from [README](`/home/lukas/repositories/my/hikeplanner/README.md`):

- Step 1: local development with Docker Compose
- Step 2: single-user or small-group MVP without auth

This plan assumes a greenfield repository and uses the architecture in [README](`/home/lukas/repositories/my/hikeplanner/README.md`): `web` (`Next.js`), `api` (`FastAPI`), `worker`, `PostgreSQL` + `PostGIS`, `Redis`, and a provider abstraction over Mapy.

## Target MVP

Deliver a locally runnable app that lets a user:

- choose start and end points
- choose round-trip or one-way trip
- enter per-day constraints for distance, time, and elevation gain/loss
- set expected number of days
- optionally add waypoints
- request a plan and see candidate routes on a map
- view route-associated POIs for sleep, water, and optionally food

The MVP should avoid auth, billing, advanced collaboration, and production deployment concerns.

## Architecture Shape

```mermaid
flowchart LR
    user[UserBrowser] --> web[NextJsWeb]
    web --> api[FastAPIApi]
    api --> planner[PlanningService]
    planner --> routing[RouteProvider]
    planner --> pois[PoiProvider]
    api --> queue[RedisQueue]
    queue --> worker[BackgroundWorker]
    api --> db[(PostgresPostGIS)]
    worker --> db
    routing --> mapy[MapyApi]
    pois --> mapy
```



## Phase 1: Bootstrap the Monorepo

Create the base repository structure and keep service boundaries clear from the start.

Planned directories:

- [web](`/home/lukas/repositories/my/hikeplanner/web`) for `Next.js`
- [api](`/home/lukas/repositories/my/hikeplanner/api`) for `FastAPI`
- [worker](`/home/lukas/repositories/my/hikeplanner/worker`) for background jobs if split from `api`
- [infra](`/home/lukas/repositories/my/hikeplanner/infra`) for Docker/local infra config
- [docs](`/home/lukas/repositories/my/hikeplanner/docs`) for API/provider/planner notes

Set up baseline project tooling:

- root `.gitignore`, environment template files, and developer onboarding notes
- frontend package management and TypeScript config
- backend Python packaging, dependency management, formatting, and tests
- shared naming conventions for DTOs and API payloads

## Phase 2: Local Development Environment

Build a `docker-compose` setup for local-only development.

Services:

- `web` with hot reload
- `api` with hot reload
- `postgres` with `PostGIS`
- `redis`
- optional `worker` container once long-running planning jobs are needed

Key outcomes:

- one command boots the stack locally
- service-to-service networking works through container names
- environment variables are centralized
- local volumes preserve database state
- health checks make startup predictable

## Phase 3: API and Domain Foundations

Implement the backend as modular services, not one large route file.

Initial backend modules:

- `routing`: provider interface plus `MapyRoutingProvider`
- `pois`: provider interface plus `MapyPoiProvider`
- `planner`: orchestrates route search and itinerary generation
- `constraints`: validates user constraints and splits route into feasible days
- `scoring`: ranks candidate routes by feasibility and usefulness
- `storage`: persistence for trip requests and generated results

Core API endpoints for MVP:

- `POST /trips/plan` to submit a planning request
- `GET /trips/{id}` to fetch the latest result
- `GET /health` for local orchestration and debugging
- optional `POST /geocode/search` if the frontend should search places through the backend

Persist only what the MVP needs:

- trip request inputs
- normalized routes
- route segments per day
- POIs linked to route geometry or checkpoints
- planning status and score metadata

## Phase 4: Provider Abstraction First

Do not let the MVP couple business logic directly to Mapy API responses.

Define clear internal models for:

- route geometry
- route summary metrics
- segment metrics per day
- POI categories: `sleep`, `water`, `food`
- geocoded points and waypoint inputs

The `planner` should consume only normalized provider outputs. This keeps later migration to another provider manageable and prevents Mapy response shapes from leaking into frontend contracts.

## Phase 5: Build the First Planning Flow

Start with a narrow but complete planning algorithm.

MVP planning logic:

- for `one-way` trips, request route candidates and select the best feasible tourist/hiking route
- for `round-trip` trips, generate a constrained set of candidate loops and rank them
- split candidate routes into daily legs using time/distance/elevation constraints
- reject routes that lack feasible overnight stopping options
- enrich each route with nearby water and optional food POIs

Start with heuristics before advanced optimization:

- use deterministic filtering and scoring first
- introduce `networkx` and `Shapely` where geometry and graph operations help
- add `OR-Tools` only when candidate generation/ranking becomes complex enough to justify it

This reduces early complexity and gets the MVP working sooner.

## Phase 6: Frontend MVP

Build a thin but functional `Next.js` client.

Primary screens:

- trip setup form
- planning results view
- map view with route overlays and POI markers
- route detail panel showing day-by-day breakdown

Frontend priorities:

- strong typed contract with backend DTOs
- map interactions for start/end selection and optional waypoints
- clear loading/error states because planning may be slow
- route comparison UI for multiple round-trip candidates

Keep state management simple unless complexity proves otherwise. Start with local component state plus server calls, then add a dedicated client-state library only if route editing becomes cumbersome.

## Phase 7: Async Jobs and Performance Guardrails

Planning may become expensive for round trips and POI enrichment.

For step 2, support one of these patterns:

- synchronous planning for simple requests and local MVP speed
- queued background planning for heavier route generation

Recommended path:

- start synchronous while endpoint behavior is still changing
- move round-trip planning and enrichment into `Redis`-backed jobs once latency becomes noticeable

Even if the first implementation runs inline, keep the code structured so planner execution can be moved into the worker with minimal refactoring.

## Phase 8: Testing and Validation

Focus testing on business correctness rather than UI polish.

Backend tests:

- constraint validation cases
- route splitting into days
- POI classification and deduplication
- provider normalization from Mapy responses into internal models
- route scoring behavior for representative scenarios

Frontend tests:

- trip form validation
- request/response rendering states
- map overlay rendering smoke tests where practical

Also add a small set of fixture-based integration tests using recorded provider responses so the planner can be validated without depending on live third-party API calls.

## Step 1 Deliverable

At the end of rollout step `1`, the repo should provide:

- a bootstrapped monorepo with `web`, `api`, and infra layout
- Docker Compose for local development
- PostGIS and Redis available locally
- basic health endpoints and app startup docs
- provider interfaces and skeleton modules ready for implementation

## Step 2 Deliverable

At the end of rollout step `2`, the repo should provide:

- a no-auth MVP that runs locally
- trip input form and map interaction
- route planning for one-way and initial round-trip support
- day-by-day constraint handling
- POI display for sleep and water, with food as optional
- persisted trip requests/results for local use and debugging

## Recommended Execution Order

1. Bootstrap repo layout and tooling.
2. Add Docker Compose with `web`, `api`, `postgres/postgis`, and `redis`.
3. Implement backend domain models, provider interfaces, and health endpoint.
4. Implement Mapy-backed routing and POI adapters with normalized DTOs.
5. Build the first planning pipeline for one-way trips.
6. Add persistence for trip requests and results.
7. Build frontend trip form and map/result views.
8. Add round-trip candidate generation and ranking.
9. Add POI enrichment, tests, and fixture-based integration coverage.
10. Introduce background jobs only after synchronous MVP behavior is stable.

