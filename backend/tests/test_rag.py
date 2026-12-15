from fastapi.testclient import TestClient

from app.main import app


def test_rag_query_returns_relevant_sample_citations() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/rag/query",
            json={"question": "What landed in Jezero Crater and when?"},
        )

    assert response.status_code == 200
    result = response.json()
    assert "Perseverance" in result["answer"]
    assert len(result["citations"]) == 1
    assert result["citations"][0]["id"] == "perseverance-landing"
    assert result["citations"][0]["section"] == "Landing and science goals"


def test_rag_query_returns_no_citations_without_matching_evidence() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/rag/query",
            json={"question": "How do black holes evaporate?"},
        )

    assert response.status_code == 200
    assert response.json() == {
        "answer": "I couldn't find that in the sample knowledge base.",
        "citations": [],
    }


def test_rag_query_combines_matching_chunks_for_a_question() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/rag/query",
            json={"question": "How far is James Webb from Earth?"},
        )

    assert response.status_code == 200
    result = response.json()
    assert "1.5 million kilometres" in result["answer"]
    assert "webb-orbit" in [citation["id"] for citation in result["citations"]]


def test_rag_query_rejects_blank_question() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/rag/query",
            json={"question": "   "},
        )

    assert response.status_code == 422
