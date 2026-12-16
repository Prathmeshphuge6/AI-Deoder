import json
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import QuizAttempt, QuizAnswerRecord
from app.schemas import QuizQuestionItem, QuizSubmitRequest, QuizSubmitResponse
from app.services.quiz_service import QuizService

router = APIRouter(prefix="/quiz", tags=["Practice & Quiz"])


@router.get("/questions", response_model=List[QuizQuestionItem])
def get_quiz_questions():
    """Retrieve built-in questions for the Python programming quiz."""
    return QuizService.get_all_questions()


@router.post("/submit", response_model=QuizSubmitResponse)
def submit_quiz(payload: QuizSubmitRequest, db: Session = Depends(get_db)):
    """Evaluate submitted quiz answers, persist attempt in SQLite, and return score & explanations."""
    try:
        score, total, percentage, topic_breakdown, results = QuizService.evaluate_quiz(payload.answers)

        student = payload.student_name or "Alex Rivera"

        # Create Quiz Attempt record
        attempt = QuizAttempt(
            student_name=student,
            score=score,
            total_questions=total,
            percentage=percentage,
            topic_breakdown=json.dumps(topic_breakdown)
        )
        db.add(attempt)
        db.flush()  # to obtain attempt.id

        # Create individual answer records
        for res in results:
            ans_record = QuizAnswerRecord(
                attempt_id=attempt.id,
                question_id=res.question_id,
                topic=res.topic,
                selected_option=res.selected_option if res.selected_option is not None else -1,
                correct_option=res.correct_option,
                is_correct=res.is_correct
            )
            db.add(ans_record)

        db.commit()
        db.refresh(attempt)

        return QuizSubmitResponse(
            attempt_id=attempt.id,
            student_name=student,
            score=score,
            total_questions=total,
            percentage=percentage,
            topic_breakdown=topic_breakdown,
            results=results
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to submit quiz: {str(e)}")
