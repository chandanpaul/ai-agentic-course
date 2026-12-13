# Master Project Instructions

Space AI Assistant is a modular, production-oriented AI platform for
space-science knowledge. The project uses Svelte 5, SvelteKit, TypeScript,
FastAPI, Python 3.12, uv, PostgreSQL, Qdrant, LangChain, and LangGraph.

## Engineering rules

- Inspect existing code and documentation before changing a feature.
- Keep frontend presentation separate from backend business logic.
- Use environment variables for secrets and deployment configuration.
- Implement one milestone at a time and verify it before proceeding.
- Add tests for behavior changes and update directly related documentation.
- Never fabricate scientific facts or citations.
- Preserve API compatibility and favor maintainable modular boundaries.

## Current milestone

The repository currently provides the initial application shell: a
SvelteKit frontend, a FastAPI health API, PostgreSQL and Qdrant service
configuration, Docker Compose orchestration, and project documentation.
RAG, agents, authentication, and voice capabilities are intentionally not
implemented yet.

