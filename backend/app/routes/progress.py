import json
from typing import List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.database import get_db
from app.models import QuizAttempt, QuizAnswerRecord, CodeActivity
from app.schemas import (
    LearningProgressResponse, QuizHistoryItem,
    TopicPerformanceItem, MistakeCategoryItem, RecentActivityItem
)

router = APIRouter(prefix="/progress", tags=["Learning Progress & Analytics"])

ALL_CURRICULUM_TOPICS = [
    "Variables and Data Types",
    "Operators",
    "Conditions",
    "Loops",
    "Functions",
    "Lists",
    "Strings",
    "Basic errors"
]


@router.get("", response_model=LearningProgressResponse)
def get_learning_progress(student_name: str = "Alex Rivera", db: Session = Depends(get_db)):
    """Computes real student analytics from stored SQLite database records."""
    try:
        # 1. Fetch Quiz Attempts
        attempts = db.query(QuizAttempt).filter(
            QuizAttempt.student_name == student_name
        ).order_by(desc(QuizAttempt.created_at)).all()

        total_quizzes = len(attempts)
        average_score = round(sum(a.percentage for a in attempts) / total_quizzes, 1) if total_quizzes > 0 else 0.0
        best_score = round(max((a.percentage for a in attempts), default=0.0), 1)

        # 2. Fetch Code Activities
        activities = db.query(CodeActivity).filter(
            CodeActivity.student_name == student_name
        ).order_by(desc(CodeActivity.created_at)).all()

        total_analyses = sum(1 for a in activities if a.activity_type == "analyze")
        total_runs = sum(1 for a in activities if a.activity_type == "run")

        # 3. Aggregate Topic Performance from Quiz Answers
        answers = db.query(QuizAnswerRecord).join(QuizAttempt).filter(
            QuizAttempt.student_name == student_name
        ).all()

        topic_stats: Dict[str, Dict[str, int]] = {t: {"attempts": 0, "correct": 0} for t in ALL_CURRICULUM_TOPICS}
        for ans in answers:
            t = ans.topic
            if t not in topic_stats:
                topic_stats[t] = {"attempts": 0, "correct": 0}
            topic_stats[t]["attempts"] += 1
            if ans.is_correct:
                topic_stats[t]["correct"] += 1

        topic_performances: List[TopicPerformanceItem] = []
        lowest_topic = None
        lowest_accuracy = 101.0

        for topic, stat in topic_stats.items():
            att = stat["attempts"]
            corr = stat["correct"]
            acc = round((corr / att) * 100, 1) if att > 0 else 0.0

            if att == 0:
                status = "Not Attempted"
            elif acc >= 85:
                status = "Mastered"
            elif acc >= 70:
                status = "Proficient"
            elif acc >= 50:
                status = "Developing"
            else:
                status = "Needs Practice"

            topic_performances.append(TopicPerformanceItem(
                topic=topic,
                attempts=att,
                correct=corr,
                accuracy_percentage=acc,
                status=status
            ))

            # Only consider topics with attempts for weakest topic calculation
            if att > 0 and acc < lowest_accuracy:
                lowest_accuracy = acc
                lowest_topic = topic

        # 4. Aggregate Mistake Categories from Code Activities & Quiz
        mistakes_counter: Dict[str, int] = {}
        for act in activities:
            if act.error_type:
                mistakes_counter[act.error_type] = mistakes_counter.get(act.error_type, 0) + 1

        # Also include quiz wrong answers as conceptual errors
        quiz_errors = sum(1 for ans in answers if not ans.is_correct)
        if quiz_errors > 0:
            mistakes_counter["Concept MCQ Errors"] = quiz_errors

        total_mistakes = sum(mistakes_counter.values())
        common_mistakes: List[MistakeCategoryItem] = []
        for cat, cnt in sorted(mistakes_counter.items(), key=lambda x: x[1], reverse=True)[:5]:
            pct = round((cnt / total_mistakes) * 100, 1) if total_mistakes > 0 else 0.0
            desc_text = f"Logged {cnt} times across code lab activities and quiz questions."
            common_mistakes.append(MistakeCategoryItem(
                category=cat,
                count=cnt,
                percentage=pct,
                description=desc_text
            ))

        # 5. Rule-Based Suggested Topic Recommendation
        if total_quizzes == 0 and len(activities) == 0:
            suggested_topic = "Variables and Data Types"
            recommendation_reason = (
                "Rule-based recommendation: No activity recorded yet. "
                "Start with fundamental Python syntax, variable definitions, and types."
            )
        elif lowest_topic and lowest_accuracy < 75.0:
            suggested_topic = lowest_topic
            recommendation_reason = (
                f"Rule-based recommendation: Your quiz accuracy in '{lowest_topic}' is {lowest_accuracy}%. "
                f"Targeting this topic will quickly elevate your overall proficiency."
            )
        elif common_mistakes and common_mistakes[0].category in ["SyntaxError", "SyntaxWarning", "Missing Colon ':'"]:
            suggested_topic = "Basic errors"
            recommendation_reason = (
                f"Rule-based recommendation: Repeated syntax errors ({common_mistakes[0].count} occurrences) detected. "
                f"Practicing error handling will help prevent syntax blocks in coding."
            )
        elif any(tp.attempts == 0 for tp in topic_performances):
            unattempted = [tp.topic for tp in topic_performances if tp.attempts == 0][0]
            suggested_topic = unattempted
            recommendation_reason = (
                f"Rule-based recommendation: You haven't taken a quiz on '{unattempted}' yet. "
                f"Give it a try to assess your understanding."
            )
        else:
            suggested_topic = "Functions"
            recommendation_reason = (
                "Rule-based recommendation: You have solid overall scores! "
                "Continue strengthening modular programming with Functions and Scope."
            )

        # 6. Recent Activity Timeline
        recent_activity: List[RecentActivityItem] = []
        # Add quiz attempts
        for a in attempts[:5]:
            recent_activity.append(RecentActivityItem(
                id=a.id,
                type="quiz",
                title=f"Quiz Completed: {a.score}/{a.total_questions} ({a.percentage}%)",
                detail=f"Scored {a.percentage}% on the comprehensive Python quiz",
                status="success" if a.percentage >= 70 else "warning",
                timestamp=a.created_at.strftime("%b %d, %H:%M") if a.created_at else "Recently"
            ))

        # Add code activities
        for act in activities[:5]:
            status_val = "success" if act.is_valid else "error"
            title_text = f"Code {act.activity_type.capitalize()}"
            detail_text = act.error_message[:80] if act.error_message else "Executed cleanly"
            recent_activity.append(RecentActivityItem(
                id=act.id + 1000,
                type=act.activity_type,
                title=title_text,
                detail=detail_text,
                status=status_val,
                timestamp=act.created_at.strftime("%b %d, %H:%M") if act.created_at else "Recently"
            ))

        # Sort combined recent activity (most recent first)
        recent_activity = recent_activity[:8]

        # 7. Quiz History for Line Chart
        quiz_history = [
            QuizHistoryItem(
                id=a.id,
                score=a.score,
                total_questions=a.total_questions,
                percentage=a.percentage,
                created_at=a.created_at.strftime("%b %d %H:%M") if a.created_at else f"Attempt #{a.id}"
            )
            for a in reversed(attempts)  # chronological order for charting
        ]

        return LearningProgressResponse(
            student_name=student_name,
            total_quizzes=total_quizzes,
            average_score=average_score,
            best_score=best_score,
            total_code_analyses=total_analyses,
            total_code_runs=total_runs,
            topic_performances=topic_performances,
            common_mistakes=common_mistakes,
            suggested_topic=suggested_topic,
            recommendation_reason=recommendation_reason,
            recent_activity=recent_activity,
            quiz_history=quiz_history
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch learning progress: {str(e)}")
