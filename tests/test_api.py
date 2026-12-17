from datetime import datetime

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


# ---------- /health ----------

def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "ok"
    assert data["version"] == "1.0.0"
    # the timestamp must be a real, readable date
    datetime.fromisoformat(data["timestamp"])


# ---------- /chat ----------

def test_chat_valid():
    response = client.post("/chat", json={"message": "Hello there"})
    assert response.status_code == 200
    assert response.json() == {"answer": "You said: Hello there"}


def test_chat_empty_message_rejected():
    response = client.post("/chat", json={"message": ""})
    assert response.status_code == 422


def test_chat_missing_field_rejected():
    response = client.post("/chat", json={})
    assert response.status_code == 422


# ---------- /quiz ----------

def test_quiz_valid():
    response = client.post(
        "/quiz", json={"topic": "Photosynthesis", "num_questions": 3}
    )
    assert response.status_code == 200

    data = response.json()
    assert data["topic"] == "Photosynthesis"
    assert data["total_questions"] == 3
    assert len(data["questions"]) == 3
    assert "options" in data["questions"][0]


def test_quiz_too_many_questions_rejected():
    response = client.post(
        "/quiz", json={"topic": "Photosynthesis", "num_questions": 50}
    )
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "num_questions"]


def test_quiz_wrong_type_rejected():
    response = client.post(
        "/quiz", json={"topic": "Photosynthesis", "num_questions": "three"}
    )
    assert response.status_code == 422


# ---------- /summarise ----------

def test_summarise_valid():
    text = (
        "Photosynthesis is how plants make food. "
        "They take in sunlight and water. "
        "They release oxygen. "
        "It happens in the chloroplasts."
    )
    response = client.post("/summarise", json={"text": text, "max_bullets": 2})
    assert response.status_code == 200

    data = response.json()
    assert data["bullet_count"] == 2
    assert len(data["summary"]) == 2


def test_summarise_text_too_short_rejected():
    response = client.post("/summarise", json={"text": "Too short", "max_bullets": 3})
    assert response.status_code == 422