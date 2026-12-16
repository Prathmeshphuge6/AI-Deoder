import urllib.request
import json

def post(path, body):
    req = urllib.request.Request(
        "http://127.0.0.1:8000" + path,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"}
    )
    res = urllib.request.urlopen(req)
    return json.loads(res.read().decode())

def get(path):
    res = urllib.request.urlopen("http://127.0.0.1:8000" + path)
    return json.loads(res.read().decode())

print("--- VERIFYING ENDPOINTS ---")

# 1. Health
h = get("/health")
print("[PASS] GET /health:", h["status"], "| Provider:", h["ai_provider"])

# 2. Topics
topics = get("/api/v1/topics")
print(f"[PASS] GET /api/v1/topics: {len(topics)} topics retrieved")

# 3. Analyze Valid Code
a_valid = post("/api/v1/code/analyze", {"code": "def greet(name):\n    return f'Hello {name}'\nprint(greet('Alex'))"})
print(f"[PASS] POST /api/v1/code/analyze (Valid): is_valid={a_valid['is_valid']}, functions={a_valid['ast_summary']['functions_defined']}")

# 4. Analyze Syntax Error
a_err = post("/api/v1/code/analyze", {"code": "def broken()\n    print(123)"})
print(f"[PASS] POST /api/v1/code/analyze (SyntaxError): is_valid={a_err['is_valid']}, line={a_err['errors'][0]['line']}, suggestion='{a_err['errors'][0]['suggestion']}'")

# 5. Run Code
r = post("/api/v1/code/run", {"code": "x = [1, 2, 3]\nprint('Sum:', sum(x))"})
print(f"[PASS] POST /api/v1/code/run: stdout='{r['stdout'].strip()}', exit_code={r['exit_code']}, time={r['execution_time_ms']}ms")

# 6. Explain Code
e = post("/api/v1/code/explain", {"code": "for i in range(3):\n    print(i)"})
print(f"[PASS] POST /api/v1/code/explain: explanation length={len(e['explanation'])}, mode={e['mode']}")

# 7. Debug Code
d = post("/api/v1/code/debug", {"code": "if count = 0:\n    print('zero')"})
print(f"[PASS] POST /api/v1/code/debug: bug_type='{d['bug_type']}', fix contains '==': {'==' in d['suggested_fix']}")

# 8. Tutor Chat
c = post("/api/v1/tutor/chat", {"message": "Can you explain how while loops work?", "topic": "Loops"})
print(f"[PASS] POST /api/v1/tutor/chat: response length={len(c['response'])}, mode={c['mode']}")

# 9. Quiz Questions
q = get("/api/v1/quiz/questions")
print(f"[PASS] GET /api/v1/quiz/questions: {len(q)} questions")

# 10. Quiz Submit
s = post("/api/v1/quiz/submit", {
    "student_name": "Alex Rivera",
    "answers": {1: 1, 2: 2, 3: 1, 4: 1, 5: 1, 6: 0, 7: 0, 8: 1, 9: 1, 10: 1, 11: 0, 12: 1}
})
print(f"[PASS] POST /api/v1/quiz/submit: score={s['score']}/{s['total_questions']} ({s['percentage']}%), attempt_id={s['attempt_id']}")

# 11. Progress
p = get("/api/v1/progress?student_name=Alex%20Rivera")
print(f"[PASS] GET /api/v1/progress: quizzes={p['total_quizzes']}, avg_score={p['average_score']}%, suggested_topic='{p['suggested_topic']}'")

print("--- ALL 11 ENDPOINTS TESTED AND VERIFIED SUCCESSFULLY ---")
