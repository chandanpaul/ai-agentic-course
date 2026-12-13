# API Status

## Currently available endpoints

| Method | URL | Status | Purpose |
| --- | --- | --- | --- |
| `GET` | `/health/live` | Implemented | Confirms the backend process is alive |
| `GET` | `/health/ready` | Implemented | Confirms PostgreSQL accepts a query |
| `GET` | `/docs` | Implemented | Swagger UI |
| `GET` | `/openapi.json` | Implemented | Machine-readable API schema |

Example:

```bash
curl http://localhost:8000/health/live
curl http://localhost:8000/health/ready
```

## APIs not yet implemented

| Capability | Intended API area | Current status |
| --- | --- | --- |
| RAG ingestion | `/api/v1/documents`, `/api/v1/ingestion` | Not implemented |
| RAG query | `/api/v1/rag/query` | Not implemented |
| Agent execution | `/api/v1/agents/run` | Not implemented |
| Authentication | `/api/v1/auth/login`, `/api/v1/auth/register` | Not implemented |
| User management | `/api/v1/users` | Not implemented |
| Conversations | `/api/v1/conversations` | Not implemented |
| Voice transcription | `/api/v1/voice/transcribe` | Not implemented |
| Text-to-speech | `/api/v1/voice/synthesize` | Not implemented |

The URLs above are proposed contracts, not active endpoints. They must be
confirmed during each implementation phase.

