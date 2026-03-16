.PHONY: up down build test api-test web-build

up:
	docker compose -f infra/docker-compose.yml up -d

down:
	docker compose -f infra/docker-compose.yml down

build:
	docker compose -f infra/docker-compose.yml build

api-test:
	cd api && uv run pytest tests/ -v

web-build:
	cd web && npm run build

test: api-test web-build
