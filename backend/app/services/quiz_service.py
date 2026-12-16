from typing import List, Dict, Any, Tuple
from app.schemas import QuizQuestionItem, QuizAnswerResult, QuizSubmitResponse

BUILTIN_QUESTIONS = [
    {
        "id": 1,
        "topic": "Variables and Data Types",
        "question": "What is the data type of the expression `type(5 / 2)` in Python 3?",
        "options": ["<class 'int'>", "<class 'float'>", "<class 'double'>", "<class 'number'>"],
        "correct_option": 1,
        "difficulty": "Easy",
        "explanation": "In Python 3, the single slash division operator `/` always produces a floating-point number (`float`), so `5 / 2` evaluates to `2.5`."
    },
    {
        "id": 2,
        "topic": "Variables and Data Types",
        "question": "Which of the following is an INVALID variable name in Python?",
        "options": ["_user_score", "score_2026", "2nd_score", "userScore"],
        "correct_option": 2,
        "difficulty": "Easy",
        "explanation": "Variable names in Python cannot begin with a digit. They can start with an underscore or letter, followed by letters, digits, and underscores."
    },
    {
        "id": 3,
        "topic": "Operators",
        "question": "What is the output of `2 ** 3 ** 2` in Python?",
        "options": ["64", "512", "36", "18"],
        "correct_option": 1,
        "difficulty": "Intermediate",
        "explanation": "The exponentiation operator `**` has right-to-left associativity. So `2 ** 3 ** 2` is evaluated as `2 ** (3 ** 2) = 2 ** 9 = 512`."
    },
    {
        "id": 4,
        "topic": "Operators",
        "question": "Which operator performs floor division (integer division) in Python?",
        "options": ["/", "//", "%", "div"],
        "correct_option": 1,
        "difficulty": "Easy",
        "explanation": "`//` is the floor division operator in Python. For example, `7 // 2` returns `3`."
    },
    {
        "id": 5,
        "topic": "Conditions",
        "question": "What is printed by: `x = 10; print('High' if x > 15 else 'Medium' if x > 5 else 'Low')`?",
        "options": ["High", "Medium", "Low", "SyntaxError"],
        "correct_option": 1,
        "difficulty": "Intermediate",
        "explanation": "Python conditional expressions (ternary operators) evaluate left-to-right. Since `x > 15` is False, it evaluates `else 'Medium' if x > 5 else 'Low'`. Since `10 > 5` is True, it returns 'Medium'."
    },
    {
        "id": 6,
        "topic": "Loops",
        "question": "What is the output of `sum(range(1, 5))`?",
        "options": ["10", "15", "5", "6"],
        "correct_option": 0,
        "difficulty": "Easy",
        "explanation": "`range(1, 5)` generates integers 1, 2, 3, and 4 (the stop value 5 is exclusive). 1 + 2 + 3 + 4 = 10."
    },
    {
        "id": 7,
        "topic": "Loops",
        "question": "When does the `else` block of a `for` or `while` loop execute in Python?",
        "options": [
            "Whenever the loop terminates normally (without hitting a `break`)",
            "Only when the loop encounters an error",
            "Only when the loop hits a `break` statement",
            "On every single iteration"
        ],
        "correct_option": 0,
        "difficulty": "Intermediate",
        "explanation": "In Python, a loop's `else` clause executes when the loop completes all iterations naturally without being terminated by a `break` statement."
    },
    {
        "id": 8,
        "topic": "Functions",
        "question": "What happens if a Python function does not explicitly execute a `return` statement?",
        "options": [
            "It raises a RuntimeError",
            "It automatically returns `None`",
            "It returns 0",
            "It returns False"
        ],
        "correct_option": 1,
        "difficulty": "Easy",
        "explanation": "Functions without an explicit `return` statement, or with a bare `return`, implicitly return `None` in Python."
    },
    {
        "id": 9,
        "topic": "Functions",
        "question": "What will `def func(a, b=[]): b.append(a); return b` return if called twice: `func(1)` then `func(2)`?",
        "options": ["[1] then [2]", "[1] then [1, 2]", "[1, 2] then [1, 2]", "Raises TypeError"],
        "correct_option": 1,
        "difficulty": "Advanced",
        "explanation": "Default argument expressions in Python are evaluated once when the function is defined. A mutable default like `[]` is shared across all function calls, leading to `[1, 2]` on the second call."
    },
    {
        "id": 10,
        "topic": "Lists",
        "question": "What is the result of `['a', 'b', 'c'][::-1]`?",
        "options": ["['a', 'b', 'c']", "['c', 'b', 'a']", "['b', 'c']", "IndexError"],
        "correct_option": 1,
        "difficulty": "Easy",
        "explanation": "The step argument `-1` in slice notation `[::-1]` reverses the sequence, producing `['c', 'b', 'a']`."
    },
    {
        "id": 11,
        "topic": "Strings",
        "question": "What is the output of `','.join(['alpha', 'beta', 'gamma'])`?",
        "options": [
            "'alpha,beta,gamma'",
            "'alpha, beta, gamma'",
            "['alpha,beta,gamma']",
            "TypeError"
        ],
        "correct_option": 0,
        "difficulty": "Easy",
        "explanation": "The `str.join(iterable)` method concatenates string elements of the iterable separated by the string delimiter without spaces unless specified in delimiter."
    },
    {
        "id": 12,
        "topic": "Basic errors",
        "question": "Which exception is raised when attempting to access a dictionary key that does not exist using bracket notation `my_dict['unknown']`?",
        "options": ["IndexError", "KeyError", "LookupError", "ValueError"],
        "correct_option": 1,
        "difficulty": "Easy",
        "explanation": "`KeyError` is raised when a mapping (dictionary) key is not found in the set of existing keys. To avoid it, you can use `my_dict.get('unknown', default)`."
    }
]


class QuizService:

    @staticmethod
    def get_all_questions() -> List[QuizQuestionItem]:
        return [
            QuizQuestionItem(
                id=q["id"],
                topic=q["topic"],
                question=q["question"],
                options=q["options"],
                difficulty=q["difficulty"]
            )
            for q in BUILTIN_QUESTIONS
        ]

    @staticmethod
    def evaluate_quiz(answers: Dict[int, int]) -> Tuple[int, int, float, Dict[str, Dict[str, Any]], List[QuizAnswerResult]]:
        score = 0
        total = len(BUILTIN_QUESTIONS)
        results: List[QuizAnswerResult] = []
        topic_stats: Dict[str, Dict[str, int]] = {}

        for q in BUILTIN_QUESTIONS:
            qid = q["id"]
            topic = q["topic"]
            if topic not in topic_stats:
                topic_stats[topic] = {"total": 0, "correct": 0}
            topic_stats[topic]["total"] += 1

            selected = answers.get(qid)
            # Check if answer key is int or str in dictionary
            if selected is None and str(qid) in answers:
                selected = answers[str(qid)]

            correct_option = q["correct_option"]
            is_correct = (selected == correct_option)

            if is_correct:
                score += 1
                topic_stats[topic]["correct"] += 1

            results.append(QuizAnswerResult(
                question_id=qid,
                topic=topic,
                question=q["question"],
                options=q["options"],
                selected_option=selected,
                correct_option=correct_option,
                is_correct=is_correct,
                explanation=q["explanation"]
            ))

        percentage = round((score / total) * 100, 1) if total > 0 else 0.0

        # Build topic breakdown with percentages
        topic_breakdown: Dict[str, Dict[str, Any]] = {}
        for topic, stat in topic_stats.items():
            t_total = stat["total"]
            t_correct = stat["correct"]
            acc = round((t_correct / t_total) * 100, 1) if t_total > 0 else 0.0
            topic_breakdown[topic] = {
                "total": t_total,
                "correct": t_correct,
                "accuracy": acc
            }

        return score, total, percentage, topic_breakdown, results
