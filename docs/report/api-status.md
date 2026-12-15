# API Status

## Currently available endpoints

| Method | URL | Status | Purpose |
| --- | --- | --- | --- |
| `GET` | `/health/live` | Implemented | Confirms the backend process is alive |
| `GET` | `/health/ready` | Implemented | Confirms PostgreSQL accepts a query |
| `GET` | `/docs` | Implemented | Swagger UI |
| `GET` | `/openapi.json` | Implemented | Machine-readable API schema |
| `POST` | `/api/v1/rag/query` | Sample implementation | Retrieves matching excerpts from a fixed sample corpus |

Example:

```bash
curl http://localhost:8000/health/live
curl http://localhost:8000/health/ready
```

Sample RAG query:

```bash
curl -X POST http://localhost:8000/api/v1/rag/query \
  -H 'Content-Type: application/json' \
  -d '{"question":"What landed in Jezero Crater and when?"}'
```

The sample endpoint uses local BM25 keyword retrieval over a small, static
space-science corpus and returns the matching excerpts as its answer. It does
not yet ingest uploads, create embeddings, use Qdrant, or call a language
model; those are future production-pipeline steps.

## APIs not yet implemented

| Capability | Intended API area | Current status |
| --- | --- | --- |
| RAG ingestion | `/api/v1/documents`, `/api/v1/ingestion` | Not implemented |
| Embedding-based RAG query and generated answers | `/api/v1/rag/query` | Not implemented; current endpoint is a lexical sample |
| Agent execution | `/api/v1/agents/run` | Not implemented |
| Authentication | `/api/v1/auth/login`, `/api/v1/auth/register` | Not implemented |
| User management | `/api/v1/users` | Not implemented |
| Conversations | `/api/v1/conversations` | Not implemented |
| Voice transcription | `/api/v1/voice/transcribe` | Not implemented |
| Text-to-speech | `/api/v1/voice/synthesize` | Not implemented |

The URLs above are proposed contracts, not active endpoints. They must be
confirmed during each implementation phase.

