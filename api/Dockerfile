FROM python:3.11-slim

WORKDIR /app

RUN pip install uv

COPY api/pyproject.toml api/
RUN cd api && uv sync --no-dev

COPY api/ api/

WORKDIR /app/api
ENV PYTHONPATH=/app/api
EXPOSE 8000

CMD ["uv", "run", "uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
