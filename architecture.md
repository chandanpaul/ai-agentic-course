# Architecture

## Repository layout

- `frontend`: SvelteKit UI and browser-side API integration.
- `backend`: FastAPI application, configuration, database access, and future
  domain services.
- `AI_CONTEXT`: persistent architecture and engineering instructions.
- `knowledge-base`: future source documents and ingestion artifacts.
- `docs`: operator and API documentation.
- `infrastructure`: deployment configuration.

## Runtime

The browser communicates with FastAPI through a configured public API URL.
FastAPI uses async SQLAlchemy to access PostgreSQL. Qdrant is provisioned
independently for later vector indexing. Docker Compose provides service
dependencies, health checks, and persistent volumes.

## Boundaries

Frontend components do not contain backend business logic. Backend modules
are organized around API, service, repository, model, and schema boundaries
as features are introduced. No RAG or agent code is included in this initial
milestone.

