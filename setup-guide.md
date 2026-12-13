# Setup Guide

## Prerequisites

- Node.js 22.17 or newer
- Python 3.12
- uv
- Docker with Compose v2

## Configure environment

```bash
cp .env.example .env
```

Update credentials before using a shared or deployed environment. The
example values are suitable only for local development.

## Run with Docker Compose

```bash
docker compose up --build
```

The frontend is exposed on port 5173, the API on 8000, PostgreSQL on 5432,
and Qdrant on 6333.

## Run services individually

```bash
cd frontend
npm ci
npm run dev
```

```bash
cd backend
uv sync
uv run uvicorn app.main:app --reload
```

## Stop and reset

```bash
docker compose down
docker compose down -v  # removes local database and vector data
```

