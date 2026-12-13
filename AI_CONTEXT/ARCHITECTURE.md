# Initial Architecture

```text
frontend/       SvelteKit presentation and browser integration
backend/        FastAPI application, configuration, and database access
infrastructure/ Deployment and operational configuration
knowledge-base/ Future source documents and ingestion artifacts
docs/           User and operator documentation
AI_CONTEXT/     Persistent project instructions and architecture context
```

The frontend calls the backend through `PUBLIC_API_BASE_URL`. The backend
uses an async SQLAlchemy engine for PostgreSQL and exposes liveness and
readiness endpoints. Qdrant is provisioned as a separate service for future
RAG indexing. Compose provides development orchestration and persistent
volumes for PostgreSQL and Qdrant.

