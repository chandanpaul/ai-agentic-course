# Services and Credentials

## Local development URLs

| Service | URL | Purpose |
| --- | --- | --- |
| Frontend | `http://localhost:5173` | User interface |
| Backend API | `http://localhost:8000` | REST API |
| Swagger UI | `http://localhost:8000/docs` | Interactive API documentation |
| OpenAPI JSON | `http://localhost:8000/openapi.json` | API schema |
| PostgreSQL | `localhost:5432` | Application database |
| Qdrant HTTP | `http://localhost:6333` | Vector database API |
| Qdrant gRPC | `localhost:6334` | Optional vector database gRPC API |

The backend uses `postgres:5432` internally because containers communicate
through the Compose network. Host tools use `localhost:5432`.

## Local development credentials

These values are development defaults from `.env.example`. They are not
production credentials and must be replaced before deployment.

| Resource | Value |
| --- | --- |
| PostgreSQL database | `space_ai` |
| PostgreSQL user | `space_ai` |
| PostgreSQL password | `space_ai` |
| PostgreSQL connection string | `postgresql+asyncpg://space_ai:space_ai@postgres:5432/space_ai` |
| Qdrant API key | None configured |
| Qdrant URL | `http://localhost:6333` |
| Frontend API URL | `http://localhost:8000` |

Qdrant currently has no authentication enabled. It must not be exposed
publicly without an API key or network-level protection.

## Container and volume names

| Service | Container | Persistent volume |
| --- | --- | --- |
| Frontend | `space-ai-platform-frontend-1` | None |
| Backend | `space-ai-platform-backend-1` | None |
| PostgreSQL | `space-ai-platform-postgres-1` | `space-ai-platform_postgres_data` |
| Qdrant | `space-ai-platform-qdrant-1` | `space-ai-platform_qdrant_data` |

## Security notes

- Never commit a real `.env` file.
- Rotate PostgreSQL credentials before any shared or production deployment.
- Add Qdrant authentication before exposing it outside localhost.
- Add secret management and TLS in the deployment phase.

