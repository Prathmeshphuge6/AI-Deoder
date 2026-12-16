from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


def get_utc_now():
    return datetime.now(timezone.utc)


class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(100), default="Alex Rivera")
    score = Column(Integer, nullable=False)
    total_questions = Column(Integer, nullable=False)
    percentage = Column(Float, nullable=False)
    topic_breakdown = Column(Text, default="{}")  # JSON string
    created_at = Column(DateTime, default=get_utc_now)

    answers = relationship("QuizAnswerRecord", back_populates="attempt", cascade="all, delete-orphan")


class QuizAnswerRecord(Base):
    __tablename__ = "quiz_answer_records"

    id = Column(Integer, primary_key=True, index=True)
    attempt_id = Column(Integer, ForeignKey("quiz_attempts.id"), nullable=False)
    question_id = Column(Integer, nullable=False)
    topic = Column(String(100), nullable=False)
    selected_option = Column(Integer, nullable=False)
    correct_option = Column(Integer, nullable=False)
    is_correct = Column(Boolean, nullable=False)
    created_at = Column(DateTime, default=get_utc_now)

    attempt = relationship("QuizAttempt", back_populates="answers")


class CodeActivity(Base):
    __tablename__ = "code_activities"

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(100), default="Alex Rivera")
    activity_type = Column(String(50), nullable=False)  # "run", "analyze", "debug", "explain"
    code_snippet = Column(Text, nullable=False)
    is_valid = Column(Boolean, default=True)
    exit_code = Column(Integer, nullable=True)
    error_type = Column(String(100), nullable=True)
    error_message = Column(Text, nullable=True)
    execution_time_ms = Column(Float, default=0.0)
    created_at = Column(DateTime, default=get_utc_now)


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(100), default="Alex Rivera")
    topic = Column(String(100), default="General")
    experience_level = Column(String(50), default="Beginner")
    role = Column(String(20), nullable=False)  # "user" or "assistant"
    content = Column(Text, nullable=False)
    ai_mode = Column(String(20), default="demo")  # "gemini" or "demo"
    created_at = Column(DateTime, default=get_utc_now)
