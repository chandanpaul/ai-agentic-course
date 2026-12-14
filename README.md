# Space AI Assistant

Space AI Assistant is a modular platform for evidence-based space-science
question answering. This repository currently contains the verified initial
application shell; RAG, agent, authentication, and voice features are
deliberately deferred to later milestones.

## Stack

- Svelte 5 + SvelteKit + TypeScript
- Python 3.12 + FastAPI + uv
- PostgreSQL 16
- Qdrant
- Docker Compose
- Node.js 22.17 or newer

## Quick start

1. Copy `.env.example` to `.env` and update secrets.
2. Install dependencies:

   ```bash
   cd frontend && npm ci
   cd ../backend && uv sync
   ```

3. Start the full stack:

   ```bash
   docker compose up --build
   ```

4. Open `http://localhost:5173`. The API documentation is available at
   `http://localhost:8000/docs`.

## Local development

Frontend:

```bash
cd frontend
npm run dev
```

Backend:

```bash
cd backend
uv run uvicorn app.main:app --reload
```

## Verification

```bash
cd frontend && npm run check && npm run build
cd ../backend && uv run ruff check . && uv run pytest
```

## Health endpoints

- `GET /health/live`: process liveness.
- `GET /health/ready`: PostgreSQL readiness.

See [architecture.md](architecture.md) and [setup-guide.md](setup-guide.md)
for details. A detailed, multi-document status report is available in
[docs/report/README.md](docs/report/README.md).
Just checking git complete flow is working correctly.
this is my second commit message to check branch PR flow