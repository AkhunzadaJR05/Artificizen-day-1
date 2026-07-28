import io
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app import rag_core

client = TestClient(app)

SAMPLE_DOC = (
    "Career Bird is a research and job opportunity aggregation platform "
    "built by Abdul Ahad as his final year project at IMSciences Peshawar, "
    "incubated at BIC IMSciences. It ingests opportunities from sources "
    "including jobs.ac.uk, UKRI, CORDIS, and NSF. Abdul Hadi contributed to "
    "the ingestion pipeline. The chatbot API in this training uses Groq for "
    "generation, sentence-transformers for embeddings, and Qdrant as the "
    "vector database."
)


@pytest.fixture(scope="module", autouse=True)
def ingest_sample_doc():
    files = {"file": ("career_bird.txt", io.BytesIO(SAMPLE_DOC.encode()), "text/plain")}
    response = client.post("/ingest", files=files)
    assert response.status_code == 200
    return response.json()


def test_ingest_returns_chunk_count(ingest_sample_doc):
    assert ingest_sample_doc["status"] == "ok"
    assert ingest_sample_doc["chunks_ingested"] >= 1
    assert ingest_sample_doc["filename"] == "career_bird.txt"


def test_known_answer_question():
    response = client.post(
        "/chat", json={"session_id": "test_session_1", "query": "What is Career Bird?"}
    )
    assert response.status_code == 200
    body = response.json()
    assert "answer" in body
    assert len(body["answer"]) > 0


def test_no_answer_question_says_i_dont_know():
    response = client.post(
        "/chat",
        json={
            "session_id": "test_session_2",
            "query": "What is the boiling point of mercury in Kelvin?",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert "i don't know" in body["answer"].lower() or "don't know" in body["answer"].lower()


def test_sources_are_returned():
    response = client.post(
        "/chat", json={"session_id": "test_session_3", "query": "What vector database is used?"}
    )
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body["sources"], list)
    assert len(body["sources"]) > 0
    assert "source" in body["sources"][0]
    assert "chunk_index" in body["sources"][0]


def test_cache_hit_on_repeated_query():
    session_id = "test_session_cache"
    query = "Who built Career Bird?"

    key = rag_core.cache_key_for(session_id, query)
    assert key not in rag_core.query_cache

    first = client.post("/chat", json={"session_id": session_id, "query": query})
    assert first.status_code == 200

    assert key in rag_core.query_cache

    second_result = rag_core.answer_query(session_id, query)
    assert second_result["cache_hit"] is True
    assert second_result["answer"] == first.json()["answer"]


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
