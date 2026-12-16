from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import ChatMessage
from app.schemas import TutorChatRequest, TutorChatResponse, TopicItem
from app.services.ai_service import AIService

router = APIRouter(tags=["AI Programming Tutor"])

SYSTEM_TOPICS: List[TopicItem] = [
    TopicItem(
        id="variables-data-types",
        name="Variables & Data Types",
        description="Understand Python dynamically typed variables, integers, floats, booleans, and type casting.",
        category="Fundamentals",
        difficulty="Beginner",
        icon="variable",
        order=1
    ),
    TopicItem(
        id="operators-expressions",
        name="Operators & Expressions",
        description="Master arithmetic, comparison, logical, and membership operators with operator precedence.",
        category="Fundamentals",
        difficulty="Beginner",
        icon="calculator",
        order=2
    ),
    TopicItem(
        id="conditions",
        name="Conditions & Branching",
        description="Control program flow with if, elif, else statements and conditional ternary expressions.",
        category="Control Flow",
        difficulty="Beginner",
        icon="git-branch",
        order=3
    ),
    TopicItem(
        id="loops",
        name="For & While Loops",
        description="Iterate over sequences, leverage range(), while loops, and control iteration with break/continue.",
        category="Control Flow",
        difficulty="Beginner",
        icon="repeat",
        order=4
    ),
    TopicItem(
        id="functions",
        name="Functions & Scope",
        description="Define modular functions with def, parameters, default arguments, return values, and variable scope.",
        category="Modular Code",
        difficulty="Intermediate",
        icon="code",
        order=5
    ),
    TopicItem(
        id="lists",
        name="Lists & Collections",
        description="Manipulate mutable sequences, indexing, slicing, appending, sorting, and list comprehensions.",
        category="Data Structures",
        difficulty="Intermediate",
        icon="layers",
        order=6
    ),
    TopicItem(
        id="strings",
        name="Strings & Text Formatting",
        description="Work with string methods (.split, .join, .strip), indexing, slicing, and modern f-strings.",
        category="Data Structures",
        difficulty="Beginner",
        icon="type",
        order=7
    ),
    TopicItem(
        id="basic-errors",
        name="Errors & Debugging",
        description="Diagnose SyntaxError, IndentationError, NameError, TypeError, and learn try-except blocks.",
        category="Diagnostics",
        difficulty="Beginner",
        icon="bug",
        order=8
    )
]


@router.get("/topics", response_model=List[TopicItem])
def get_topics():
    """Returns list of curated Python programming topics."""
    return SYSTEM_TOPICS


@router.post("/tutor/chat", response_model=TutorChatResponse)
async def tutor_chat(payload: TutorChatRequest, db: Session = Depends(get_db)):
    """Interactive chat with AI Tutor (Gemini or Rule-Based Demo Mode)."""
    try:
        # Save user message
        user_msg = ChatMessage(
            student_name=payload.student_name or "Alex Rivera",
            topic=payload.topic or "General",
            experience_level=payload.experience_level or "Beginner",
            role="user",
            content=payload.message,
            ai_mode="input"
        )
        db.add(user_msg)
        db.commit()

        # Generate response
        history_dicts = [{"role": h.role, "content": h.content} for h in (payload.history or [])]
        ai_res = await AIService.chat_tutor(
            message=payload.message,
            topic=payload.topic or "General",
            experience_level=payload.experience_level or "Beginner",
            history=history_dicts
        )

        # Save assistant message
        bot_msg = ChatMessage(
            student_name=payload.student_name or "Alex Rivera",
            topic=payload.topic or "General",
            experience_level=payload.experience_level or "Beginner",
            role="assistant",
            content=ai_res["response"],
            ai_mode=ai_res["mode"]
        )
        db.add(bot_msg)
        db.commit()

        return TutorChatResponse(
            response=ai_res["response"],
            mode=ai_res["mode"],
            suggested_topics=ai_res.get("suggested_topics", []),
            code_examples=ai_res.get("code_examples", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Tutor chat error: {str(e)}")
