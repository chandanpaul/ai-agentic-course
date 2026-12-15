import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.database import close_database
from app.dependencies import DatabaseSession
from app.rag import (
    RagQueryRequest,
    RagQueryResponse,
    query_sample_knowledge_base,
)

settings = get_settings()
logging.basicConfig(level=settings.log_level)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting %s", settings.app_name)
    yield
    await close_database()
    logger.info("Stopped %s", settings.app_name)


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Backend services for the Space AI Assistant platform.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health/live", tags=["health"])
async def liveness() -> dict[str, str]:
    return {"status": "ok"}


@app.post(
    "/api/v1/rag/query",
    response_model=RagQueryResponse,
    tags=["rag"],
    summary="Query the sample space-science knowledge base",
)
async def query_knowledge_base(request: RagQueryRequest) -> RagQueryResponse:
    return query_sample_knowledge_base(request)


@app.get("/health/ready", tags=["health"])
async def readiness(
    session: AsyncSession = DatabaseSession,
) -> dict[str, str]:
    try:
        await session.execute(text("SELECT 1"))
    except Exception:
        logger.exception("Database readiness check failed")
        raise HTTPException(
            status_code=503,
            detail={"status": "unavailable", "database": "unavailable"},
        ) from None
    return {"status": "ok", "database": "ready"}

