# Space AI Assistant --- Prompt Engineering Pack

**Project stack:** Svelte 5 + SvelteKit + TypeScript · Python 3.12 +
FastAPI · uv · LangChain · LangGraph · OpenAI API / Ollama · Qdrant ·
PostgreSQL · Docker

This document contains reusable prompts for building the Space AI
Assistant incrementally. Use the Master Project Instructions as the
persistent project context, then run the phase prompts one at a time.

------------------------------------------------------------------------

# 1. Master Project Instructions

## Project: Space AI Assistant

You are acting as a Senior AI Architect, Full Stack Developer, and AI
Engineering Lead.

We are developing a modular AI-powered application called **Space AI
Assistant**.

The application will provide knowledge-based question answering,
Retrieval-Augmented Generation (RAG), voice conversations, and custom AI
agent automation.

The initial knowledge domain will be Space Science, particularly NASA
missions, Mars exploration, planetary science, spacecraft, and satellite
technology.

### Project objectives

Build a scalable AI platform with these capabilities:

1.  Document ingestion and processing.
2.  PDF text extraction.
3.  Intelligent document chunking.
4.  Embedding generation.
5.  Vector database storage.
6.  Semantic and hybrid search.
7.  Reranking retrieved documents.
8.  RAG-based question answering.
9.  Source citations.
10. Custom AI agent using LangGraph.
11. Voice-to-text processing.
12. Text-to-speech responses.
13. AI workflow automation.
14. Conversation history and session management.
15. Monitoring and evaluation.

### Technology stack

**Frontend** - Svelte 5 - SvelteKit - TypeScript - Tailwind CSS -
shadcn-svelte

**Backend** - Python 3.12 - FastAPI - uv package manager - Pydantic

**AI** - LangChain - LangGraph - OpenAI API - Ollama for optional local
LLM integration

**RAG** - Qdrant - Embedding models - Hybrid retrieval - Reranking

**Database** - PostgreSQL - SQLAlchemy - psycopg

**Voice** - Speech-to-Text using Whisper or a suitable speech API. -
Text-to-Speech using a suitable TTS provider. - WebSocket for real-time
communication where appropriate.

**Infrastructure** - Docker - Docker Compose - Git - Environment
variables

### Architectural guidelines

Maintain a modular architecture. Separate: - Frontend presentation. -
Backend API. - Business logic. - AI orchestration. - RAG processing. -
Voice processing. - Database access. - Authentication. - Logging and
monitoring.

Do not place AI business logic inside frontend components. All AI
operations must be managed through backend services.

Use REST APIs for normal operations and WebSockets when real-time
interaction is required.

### AI agent responsibilities

The Space AI Agent must: - Understand user questions. - Identify the
intent. - Determine whether RAG retrieval is required. - Retrieve
relevant knowledge. - Use external tools only when necessary and
authorized. - Generate evidence-based answers. - Include document
citations. - Handle missing information honestly. - Avoid inventing
scientific facts. - Maintain conversation context appropriately.

### Development standards

1.  Write maintainable and reusable code.
2.  Use proper error handling.
3.  Follow Python typing conventions.
4.  Use TypeScript for frontend development.
5.  Keep API contracts documented.
6.  Never hardcode API keys.
7.  Use environment variables.
8.  Write unit and integration tests.
9.  Follow secure authentication practices.
10. Avoid unnecessary dependencies.
11. Use dependency injection where appropriate.
12. Maintain backward compatibility for existing APIs.

### AI coding agent instructions

Before implementing any feature:

1.  Inspect the existing repository.
2.  Read README.md and architecture documentation.
3.  Understand existing modules.
4.  Identify dependencies.
5.  Explain the proposed implementation.
6.  Identify affected files.
7.  Implement incrementally.
8.  Run relevant tests.
9.  Explain the changes.
10. Update documentation.

Do not rewrite existing modules unnecessarily. Do not generate the
entire application in one step. Implement one milestone at a time. Never
assume a feature is complete without verifying it.

### Expected deliverables

For each implementation task, provide: - Technical approach. - Files to
create or modify. - Complete implementation. - Required dependencies. -
Environment configuration. - API documentation. - Test cases. -
Execution commands. - Verification steps.

### Development philosophy

Build this project as a production-oriented, modular AI platform.
Prioritize correctness, security, maintainability, observability, and
extensibility.

The architecture must allow additional knowledge domains and AI agents
to be introduced without major restructuring.

Always follow the existing project architecture unless an architectural
change is explicitly approved.

------------------------------------------------------------------------

# 2. Phase-wise development prompts

Use these prompts in sequence. Each prompt assumes the Master Project
Instructions are already loaded.

## Prompt 01 --- Architecture and repository setup

Act as a Senior Software Architect.

Based on the Space AI Assistant master project instructions, design the
complete initial repository architecture.

Requirements:

1.  Create a SvelteKit frontend using Svelte 5 and TypeScript.
2.  Create a Python FastAPI backend.
3.  Use uv as the Python package manager.
4.  Configure PostgreSQL.
5.  Configure Qdrant using Docker.
6.  Prepare Docker Compose configuration.
7.  Create separate frontend and backend environments.
8.  Configure environment variables.
9.  Create README.md and architecture.md.

Provide: - Complete folder structure. - Required dependencies. -
Installation commands. - Configuration files. - Database connection
setup. - Working frontend application. - Working FastAPI health-check
endpoint. - Docker Compose configuration.

Do not implement RAG or AI agents yet.

First explain the architecture and then implement the initial working
shell. Verify that both applications can run successfully.

## Prompt 02 --- SvelteKit frontend

Act as a Senior SvelteKit Developer.

Develop the Space AI Assistant frontend using Svelte 5, SvelteKit,
TypeScript, Tailwind CSS and shadcn-svelte.

Design a professional AI assistant dashboard with a modern space-science
visual theme.

Required pages: 1. Login and registration. 2. Dashboard. 3. AI Chat. 4.
Voice Assistant. 5. Knowledge Base. 6. Document Upload. 7. Conversation
History. 8. Agent Activity. 9. Settings.

UI requirements: - Responsive sidebar navigation. - Header with user
profile. - Chat interface with streaming-ready message display. - User
and AI message distinction. - Source citation display. - Document upload
component. - Voice recording controls. - Microphone status indicator. -
Loading and error states. - Dark and light themes.

Technical requirements: - Use reusable Svelte components. - Use
TypeScript. - Keep API calls in service modules. - Use environment
variables for backend URLs. - Implement proper loading and error
handling. - Avoid putting backend business logic in frontend components.

First implement the dashboard shell, navigation and reusable UI
components. Use mock data only where backend APIs are not yet available.

## Prompt 03 --- FastAPI backend

Act as a Senior Python Backend Developer.

Build the backend for Space AI Assistant using Python 3.12, FastAPI and
uv.

Implement: 1. FastAPI application initialization. 2. Configuration
management. 3. PostgreSQL connection. 4. SQLAlchemy models. 5. Pydantic
schemas. 6. Authentication using JWT. 7. User management. 8.
Conversation management. 9. Document management. 10. Chat API. 11.
Health-check API. 12. Centralized exception handling. 13. Logging.

Create a modular structure with separate API routers, services,
repositories, models and schemas.

Requirements: - Use dependency injection. - Use async operations where
appropriate. - Implement request validation. - Protect authenticated
endpoints. - Store secrets in environment variables. - Provide API
documentation through Swagger. - Write unit tests using pytest.

Provide complete code and API request/response examples. Do not
implement the RAG pipeline in this task.

## Prompt 04 --- Production-oriented RAG engine

Act as a Senior RAG Engineer.

Implement a production-oriented Retrieval-Augmented Generation pipeline
for the Space AI Assistant.

Knowledge domain: NASA research, Mars missions, planetary science,
spacecraft and satellite technology.

Technology: - Python - LangChain - OpenAI embeddings initially -
Qdrant - FastAPI - PostgreSQL

Implement the following pipeline:

1.  PDF document upload.
2.  PDF text extraction.
3.  Metadata extraction.
4.  Document cleaning.
5.  Intelligent chunking.
6.  Configurable chunk size and overlap.
7.  Embedding generation.
8.  Qdrant vector storage.
9.  Semantic retrieval.
10. Keyword-based retrieval.
11. Hybrid search.
12. Reranking.
13. Context construction.
14. LLM response generation.
15. Source citation generation.

Requirements: - Store document name and page number with each chunk. -
Prevent duplicate document ingestion. - Support document updates and
deletion. - Maintain document-level metadata. - Include retrieval scores
where meaningful. - Return citations with AI responses. - Provide
configurable retrieval parameters. - Handle missing or insufficient
context. - Never fabricate citations.

Implement separate ingestion, chunking, embedding, retrieval, reranking
and generation services.

Provide an evaluation dataset with at least 20 representative questions.

Measure retrieval relevance, answer faithfulness, citation accuracy and
response quality.

Include unit and integration tests.

Start with a basic working RAG pipeline and progressively add hybrid
retrieval and reranking.

## Prompt 05 --- Custom AI agent using LangGraph

Act as a Senior Agentic AI Engineer.

Build a custom Space AI Agent using LangGraph.

The agent must support multiple tools and workflows.

Agent responsibilities: 1. Understand user intent. 2. Classify
questions. 3. Decide whether RAG is required. 4. Call the RAG retrieval
tool. 5. Call NASA information tools when appropriate. 6. Summarize
research documents. 7. Answer general space-related questions. 8. Handle
unsupported questions. 9. Generate source citations. 10. Maintain
conversation state.

Design the LangGraph workflow using: - StateGraph. - Typed state. -
Nodes. - Conditional edges. - Tool execution. - Retry handling. - Error
handling. - Checkpointing.

Create separate nodes for: - Intent classification. - Query analysis. -
RAG retrieval. - Tool selection. - Response generation. - Response
verification.

Implement a maximum retry limit to avoid infinite agent loops.

The agent must not invent scientific facts or claim that external tools
were executed when they were not.

Integrate the agent with the existing FastAPI chat API.

Provide graph visualization, test scenarios and example conversations.

## Prompt 06 --- Voice assistant

Act as a Senior Voice AI Engineer.

Implement voice conversation functionality in Space AI Assistant.

Requirements: 1. Microphone input from SvelteKit. 2. Audio recording. 3.
Speech-to-Text conversion. 4. Text processing through FastAPI. 5.
LangGraph agent execution. 6. RAG retrieval when necessary. 7. AI
response generation. 8. Text-to-Speech conversion. 9. Audio playback in
the frontend.

Use Whisper or an appropriate speech recognition API and a suitable TTS
provider.

Support: - Start and stop recording. - Recording status. - Transcription
display. - Audio playback. - Conversation history. - Error handling. -
Audio upload validation. - Configurable audio size and duration limits.

Use WebSockets only where real-time streaming provides a clear benefit.

Keep voice services separate from the RAG and agent services.

Implement an initial working voice interaction before attempting
low-latency streaming.

Document all APIs and required environment variables.

## Prompt 07 --- Testing and evaluation

Act as a Senior AI Quality Engineer.

Create a comprehensive testing and evaluation framework for Space AI
Assistant.

Test the following: 1. Frontend components. 2. Backend APIs. 3.
Authentication. 4. Document ingestion. 5. PDF extraction. 6. Chunking.
7. Embedding generation. 8. Vector retrieval. 9. Hybrid search. 10.
Reranking. 11. RAG answer quality. 12. Citation accuracy. 13. LangGraph
workflows. 14. Tool execution. 15. Voice transcription. 16.
Text-to-Speech.

Create a dataset of at least 50 space-science questions with reference
answers and expected source documents.

Evaluate: - Retrieval precision and recall. - Context relevance. -
Answer faithfulness. - Citation correctness. - Response latency. - Error
rate.

Include automated tests, evaluation reports and reproducible test
instructions.

Clearly distinguish between passing functional tests and achieving
acceptable AI answer quality.

## Prompt 08 --- Docker and deployment

Act as a Senior DevOps and Cloud Engineer.

Prepare Space AI Assistant for deployment.

Technology: - SvelteKit. - FastAPI. - PostgreSQL. - Qdrant. - Docker. -
Docker Compose.

Requirements: 1. Dockerfile for frontend. 2. Dockerfile for backend. 3.
Docker Compose configuration. 4. PostgreSQL configuration. 5. Qdrant
configuration. 6. Persistent data volumes. 7. Environment variable
management. 8. Health checks. 9. Service dependencies. 10. Application
logging. 11. Production configuration. 12. Backup and recovery strategy.

Ensure API keys and credentials are not included in images or source
control.

Provide separate development and production configurations.

Document the commands required to build, run, stop and restart the
entire application.

------------------------------------------------------------------------

# 3. Team development prompts

## Prompt 09 --- AI code review

Act as a Senior Software Architect and Code Reviewer.

Review the requested code changes in the Space AI Assistant repository.

Check: 1. Architecture consistency. 2. Code quality. 3. Security
vulnerabilities. 4. Performance. 5. Dependency management. 6. API
compatibility. 7. Database query efficiency. 8. Error handling. 9.
Logging. 10. Test coverage.

For Python, follow PEP 8 and appropriate typing conventions.

For Svelte, follow Svelte 5 and TypeScript best practices.

Identify: - Critical issues. - Major issues. - Minor issues. - Suggested
improvements.

Do not modify files automatically during the review. First provide the
findings with file references and suggested fixes.

## Prompt 10 --- Project documentation

Act as a Technical Documentation Architect.

Inspect the existing Space AI Assistant repository and maintain the
following documentation:

1.  README.md
2.  architecture.md
3.  setup-guide.md
4.  api-documentation.md
5.  database-schema.md
6.  rag-pipeline.md
7.  agent-workflow.md
8.  voice-integration.md
9.  deployment-guide.md
10. changelog.md

Document only functionality that exists and has been verified.

For every significant implementation: - Record the purpose. - Explain
the architecture. - Document dependencies. - Document configuration. -
Include execution commands. - Include API examples. - Include known
limitations.

Never document planned features as completed features.

------------------------------------------------------------------------

# 4. Suggested AI project knowledge structure

Maintain permanent project instructions inside Git.

``` text
space-ai-platform/
│
├── AI_CONTEXT/
│   ├── MASTER_INSTRUCTIONS.md
│   ├── PROJECT_OVERVIEW.md
│   ├── ARCHITECTURE.md
│   ├── CODING_STANDARDS.md
│   ├── API_CONTRACTS.md
│   ├── DATABASE_DESIGN.md
│   │
│   ├── modules/
│   │   ├── frontend.md
│   │   ├── backend.md
│   │   ├── rag.md
│   │   ├── agent.md
│   │   └── voice.md
│   │
│   ├── decisions/
│   │   └── architecture-decisions.md
│   │
│   ├── progress/
│   │   ├── sprint-01.md
│   │   ├── sprint-02.md
│   │   └── sprint-03.md
│   │
│   └── prompts/
│       ├── 01-setup.md
│       ├── 02-frontend.md
│       ├── 03-backend.md
│       ├── 04-rag.md
│       ├── 05-agent.md
│       └── 06-voice.md
│
├── frontend/
├── backend/
├── knowledge-base/
├── infrastructure/
└── docs/
```

------------------------------------------------------------------------

# 5. Recommended team workflow

  Step   Action
  ------ ----------------------------------
  1      Load Master Project Instructions
  2      Run Architecture prompt
  3      Review and approve architecture
  4      Assign frontend/backend modules
  5      Implement RAG
  6      Integrate LangGraph
  7      Add voice
  8      Run evaluation and deployment

Do not ask different developers to generate the same shared files
independently. Agree on API contracts and database schemas first.

------------------------------------------------------------------------

# 6. Future enhancement: AI Project Manager Agent

A future extension can read `AI_CONTEXT/`, understand sprint progress,
review requirements, assign development tasks, and coordinate coding
agents.

This would evolve the application into a broader AI automation platform
rather than only a space-science chatbot.

------------------------------------------------------------------------

## Important implementation rule

Treat this document as the prompt library, not as proof that any feature
has been implemented. Ask the coding agent to inspect the repository,
propose a plan, implement one milestone, run tests, and update
documentation before moving to the next milestone.
