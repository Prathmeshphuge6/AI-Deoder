from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


# --- Topic Schemas ---
class TopicItem(BaseModel):
    id: str
    name: str
    description: str
    category: str
    difficulty: str
    icon: str
    order: int


# --- Tutor Chat Schemas ---
class ChatMessageHistoryItem(BaseModel):
    role: str
    content: str


class TutorChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="Question or prompt from student")
    topic: Optional[str] = "Variables and Data Types"
    experience_level: Optional[str] = "Beginner"
    student_name: Optional[str] = "Alex Rivera"
    history: Optional[List[ChatMessageHistoryItem]] = []


class TutorChatResponse(BaseModel):
    response: str
    mode: str  # "gemini" or "demo"
    suggested_topics: List[str] = []
    code_examples: List[str] = []


# --- Code Analysis Schemas ---
class CodeErrorItem(BaseModel):
    line: Optional[int] = None
    column: Optional[int] = None
    end_line: Optional[int] = None
    message: str
    error_type: str
    suggestion: str


class ASTSummary(BaseModel):
    functions_defined: List[str] = []
    classes_defined: List[str] = []
    loops_count: int = 0
    conditionals_count: int = 0
    imports: List[str] = []
    nodes_count: int = 0


class CodeAnalyzeRequest(BaseModel):
    code: str
    student_name: Optional[str] = "Alex Rivera"


class CodeAnalyzeResponse(BaseModel):
    is_valid: bool
    errors: List[CodeErrorItem] = []
    warnings: List[CodeErrorItem] = []
    ast_summary: ASTSummary
    metrics: Dict[str, Any] = {}


# --- Code Run Schemas ---
class CodeRunRequest(BaseModel):
    code: str
    student_name: Optional[str] = "Alex Rivera"


class CodeRunResponse(BaseModel):
    stdout: str
    stderr: str
    exit_code: int
    execution_time_ms: float
    warning: str


# --- Code Explain Schemas ---
class CodeExplainRequest(BaseModel):
    code: str
    topic: Optional[str] = None
    level: Optional[str] = "Beginner"
    student_name: Optional[str] = "Alex Rivera"


class ExplanationSection(BaseModel):
    section: str
    text: str


class CodeExplainResponse(BaseModel):
    explanation: str
    breakdown: List[ExplanationSection] = []
    mode: str


# --- Code Debug Schemas ---
class CodeDebugRequest(BaseModel):
    code: str
    error_context: Optional[str] = None
    student_name: Optional[str] = "Alex Rivera"


class CodeDebugResponse(BaseModel):
    analysis: str
    bug_type: str
    suggested_fix: str
    explanation: str
    mode: str


# --- Quiz Schemas ---
class QuizQuestionItem(BaseModel):
    id: int
    topic: str
    question: str
    options: List[str]
    difficulty: str


class QuizSubmitRequest(BaseModel):
    student_name: Optional[str] = "Alex Rivera"
    answers: Dict[int, int]  # question_id -> selected_option index (0-based)


class QuizAnswerResult(BaseModel):
    question_id: int
    topic: str
    question: str
    options: List[str]
    selected_option: Optional[int]
    correct_option: int
    is_correct: bool
    explanation: str


class QuizSubmitResponse(BaseModel):
    attempt_id: int
    student_name: str
    score: int
    total_questions: int
    percentage: float
    topic_breakdown: Dict[str, Dict[str, Any]]
    results: List[QuizAnswerResult]


# --- Learning Progress Schemas ---
class QuizHistoryItem(BaseModel):
    id: int
    score: int
    total_questions: int
    percentage: float
    created_at: str


class TopicPerformanceItem(BaseModel):
    topic: str
    attempts: int
    correct: int
    accuracy_percentage: float
    status: str  # "Needs Practice", "Developing", "Proficient", "Mastered"


class MistakeCategoryItem(BaseModel):
    category: str
    count: int
    percentage: float
    description: str


class RecentActivityItem(BaseModel):
    id: int
    type: str  # "quiz", "run", "analyze", "debug"
    title: str
    detail: str
    status: str  # "success", "error", "warning"
    timestamp: str


class LearningProgressResponse(BaseModel):
    student_name: str
    total_quizzes: int
    average_score: float
    best_score: float
    total_code_analyses: int
    total_code_runs: int
    topic_performances: List[TopicPerformanceItem]
    common_mistakes: List[MistakeCategoryItem]
    suggested_topic: str
    recommendation_reason: str
    recent_activity: List[RecentActivityItem]
    quiz_history: List[QuizHistoryItem]
