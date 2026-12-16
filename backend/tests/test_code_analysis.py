from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_code_analysis_valid_syntax():
    valid_code = (
        "def calculate_total(prices):\n"
        "    total = 0\n"
        "    for p in prices:\n"
        "        total += p\n"
        "    return total\n"
        "\n"
        "result = calculate_total([10, 20, 30])\n"
        "print(result)\n"
    )
    response = client.post("/api/v1/code/analyze", json={"code": valid_code, "student_name": "Test User"})
    assert response.status_code == 200
    data = response.json()
    assert data["is_valid"] is True
    assert len(data["errors"]) == 0
    assert "calculate_total" in data["ast_summary"]["functions_defined"]
    assert data["ast_summary"]["loops_count"] == 1


def test_code_analysis_syntax_error_detected():
    broken_code = (
        "def broken_function()\n"  # Missing colon
        "    print('hello world')\n"
    )
    response = client.post("/api/v1/code/analyze", json={"code": broken_code, "student_name": "Test User"})
    assert response.status_code == 200
    data = response.json()
    assert data["is_valid"] is False
    assert len(data["errors"]) > 0
    # Must report line number and useful suggestion
    err = data["errors"][0]
    assert err["line"] is not None
    assert len(err["suggestion"]) > 0


def test_code_runner_execution():
    code = "name = 'Python'\nprint(f'Hello {name} 3!')"
    response = client.post("/api/v1/code/run", json={"code": code, "student_name": "Test User"})
    assert response.status_code == 200
    data = response.json()
    assert data["exit_code"] == 0
    assert "Hello Python 3!" in data["stdout"]
    assert "LOCAL DEMO RUNNER" in data["warning"]


def test_code_debug_endpoint():
    code_with_bug = "if x = 10:\n    print('ten')"
    response = client.post("/api/v1/code/debug", json={"code": code_with_bug, "student_name": "Test User"})
    assert response.status_code == 200
    data = response.json()
    assert "suggested_fix" in data
    assert "==" in data["suggested_fix"]
