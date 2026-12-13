from unittest.mock import AsyncMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings
from app.dependencies import get_session
from app.main import app


@pytest.fixture
def client() -> TestClient:
    session = AsyncMock(spec=AsyncSession)
    session.execute.return_value = None
    app.dependency_overrides[get_session] = lambda: session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_liveness(client: TestClient) -> None:
    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_cors_origins_accept_comma_separated_values() -> None:
    settings = Settings(
        cors_origins="http://localhost:5173,http://localhost:4173"
    )

    assert settings.cors_origins == [
        "http://localhost:5173",
        "http://localhost:4173",
    ]


def test_readiness(client: TestClient) -> None:
    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ready"}


def test_readiness_failure(client: TestClient) -> None:
    session = AsyncMock(spec=AsyncSession)
    session.execute.side_effect = RuntimeError("database unavailable")
    app.dependency_overrides[get_session] = lambda: session

    response = client.get("/health/ready")

    assert response.status_code == 503
    assert response.json() == {
        "detail": {"status": "unavailable", "database": "unavailable"}
    }

