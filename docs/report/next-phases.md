# What Needs to Be Done Next

## Phase 02: Frontend product screens

- Add login and registration pages.
- Add dashboard, chat, voice, knowledge-base, upload, history, agent, and
  settings pages.
- Create reusable Svelte components.
- Add API service modules and loading/error states.
- Add light and dark themes.
- Replace the initial landing page with the full application shell.

## Phase 03: Backend domain APIs

- Add modular routers, services, repositories, models, and schemas.
- Add SQLAlchemy migrations and database models.
- Add JWT authentication and password hashing.
- Add users, conversations, documents, and chat APIs.
- Add centralized exception handling and structured logging.
- Add authorization and API tests.

## Phase 04: RAG pipeline

- Add PDF upload and extraction.
- Add metadata extraction, cleaning, chunking, and deduplication.
- Add embedding providers and configurable chunk parameters.
- Add Qdrant collections and document/version tracking in PostgreSQL.
- Add semantic, keyword, and hybrid retrieval.
- Add reranking and context construction.
- Add grounded generation and citation validation.
- Add an evaluation dataset and retrieval/answer quality metrics.

## Phase 05: LangGraph agent

- Add typed state and a StateGraph workflow.
- Add intent, query analysis, retrieval, tool selection, generation, and
  verification nodes.
- Add retry limits, checkpointing, and explicit error handling.
- Integrate the agent with the chat API.
- Add agent workflow tests and example conversations.

## Phase 06: Voice assistant

- Add browser microphone recording and upload validation.
- Add speech-to-text with Whisper or a hosted provider.
- Add text-to-speech.
- Add audio playback and conversation-history integration.
- Add duration and file-size limits.
- Add voice-specific tests and API documentation.

## Phase 07: Testing and evaluation

- Add frontend component tests.
- Add backend integration tests for every domain API.
- Add RAG retrieval and citation evaluation.
- Add agent/tool execution tests.
- Add voice tests.
- Define pass/fail quality thresholds separately from functional tests.

## Phase 08: Production deployment

- Add production Compose configuration.
- Add secure secret management and TLS.
- Configure authenticated Qdrant access.
- Add backups and restore procedures.
- Add monitoring, alerting, and log retention.
- Add CI/CD and deployment documentation.

