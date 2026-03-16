# Development Guide

## Prerequisites

- Docker and Docker Compose
- Node.js 20+ (for local frontend dev)
- Python 3.11+ (for local backend dev)

## Quick Start

```bash
# Copy environment template
cp .env.example .env

# Add your Mapy API key to .env (get from https://developer.mapy.com/)

# Start all services (from project root)
docker compose -f infra/docker-compose.yml up -d

# Or run in foreground to see logs
docker compose -f infra/docker-compose.yml up

# Web: http://localhost:3000
# API: http://localhost:8000
# API docs: http://localhost:8000/docs
```

## Project Structure

- `web/` - Next.js frontend
- `api/` - FastAPI backend
- `worker/` - Background job processor
- `infra/` - Docker and local infrastructure
- `docs/` - Documentation

## Local Development Without Docker

For faster iteration, run services locally:

```bash
# Terminal 1: PostgreSQL + Redis (Docker)
docker compose -f infra/docker-compose.yml up postgres redis -d

# Terminal 2: API
cd api && uv run uvicorn api.main:app --reload

# Terminal 3: Web
cd web && npm run dev
```

Set `DATABASE_URL=postgresql://hikeplanner:hikeplanner@localhost:5432/hikeplanner` and `REDIS_URL=redis://localhost:6379/0` in `.env` when running outside Docker.
