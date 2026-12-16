from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_quiz_questions():
    response = client.get("/api/v1/quiz/questions")
    assert response.status_code == 200
    questions = response.json()
    assert len(questions) >= 10
    topics = {q["topic"] for q in questions}
    assert "Variables and Data Types" in topics
    assert "Operators" in topics
    assert "Conditions" in topics
    assert "Loops" in topics
    assert "Functions" in topics
    assert "Lists" in topics


def test_submit_quiz_and_progress_persistence():
    # Submit answers for the 12 questions (e.g. answer some correctly)
    answers = {
        1: 1,  # correct (float)
        2: 2,  # correct (2nd_score)
        3: 1,  # correct (512)
        4: 1,  # correct (//)
        5: 1,  # correct (Medium)
        6: 0,  # correct (10)
        7: 0,  # correct (without break)
        8: 1,  # correct (None)
        9: 1,  # correct ([1] then [1, 2])
        10: 1, # correct (['c', 'b', 'a'])
        11: 0, # correct ('alpha,beta,gamma')
        12: 1  # correct (KeyError)
    }

    submit_payload = {
        "student_name": "Test Runner",
        "answers": answers
    }

    response = client.post("/api/v1/quiz/submit", json=submit_payload)
    assert response.status_code == 200
    result = response.json()
    assert result["score"] == 12
    assert result["total_questions"] == 12
    assert result["percentage"] == 100.0
    assert len(result["results"]) == 12
    assert result["results"][0]["is_correct"] is True
    assert len(result["results"][0]["explanation"]) > 0

    # Verify progress endpoint retrieves the saved attempt
    prog_res = client.get("/api/v1/progress?student_name=Test Runner")
    assert prog_res.status_code == 200
    prog_data = prog_res.json()
    assert prog_data["total_quizzes"] >= 1
    assert prog_data["average_score"] == 100.0
    assert prog_data["best_score"] == 100.0
    assert len(prog_data["topic_performances"]) >= 8
    assert len(prog_data["quiz_history"]) >= 1
