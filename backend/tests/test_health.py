from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "ai_provider" in data
    assert "version" in data


def test_get_topics():
    response = client.get("/api/v1/topics")
    assert response.status_code == 200
    topics = response.json()
    assert len(topics) >= 8
    assert any(t["name"] == "Variables & Data Types" for t in topics)


def test_tutor_chat_demo_mode():
    response = client.post("/api/v1/tutor/chat", json={
        "message": "Explain for loops and how range works in Python",
        "topic": "Loops",
        "experience_level": "Beginner",
        "student_name": "Test Alex"
    })
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    assert len(data["response"]) > 0
    assert data["mode"] in ["gemini", "demo"]


def test_code_explain_endpoint():
    code = "for i in range(5):\n    print(i * 2)"
    response = client.post("/api/v1/code/explain", json={
        "code": code,
        "topic": "Loops",
        "level": "Beginner",
        "student_name": "Test Alex"
    })
    assert response.status_code == 200
    data = response.json()
    assert "explanation" in data
    assert len(data["explanation"]) > 0
