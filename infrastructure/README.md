# Infrastructure

The root `compose.yaml` defines development orchestration for the frontend,
backend, PostgreSQL, and Qdrant. Persistent volumes are named
`postgres_data` and `qdrant_data`.

Production-specific hardening, secrets management, backups, and deployment
configuration are intentionally deferred to the deployment milestone.

