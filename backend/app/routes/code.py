from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import CodeActivity
from app.schemas import (
    CodeAnalyzeRequest, CodeAnalyzeResponse,
    CodeRunRequest, CodeRunResponse,
    CodeExplainRequest, CodeExplainResponse,
    CodeDebugRequest, CodeDebugResponse
)
from app.services.code_analysis import CodeAnalysisService
from app.services.code_runner import CodeRunnerService
from app.services.ai_service import AIService

router = APIRouter(prefix="/code", tags=["Code Lab & Debugger"])


@router.post("/analyze", response_model=CodeAnalyzeResponse)
def analyze_code(payload: CodeAnalyzeRequest, db: Session = Depends(get_db)):
    """AST & Compile-based syntax and semantic rule analysis."""
    try:
        result = CodeAnalysisService.analyze(payload.code)

        # Log activity into DB
        err_type = result.errors[0].error_type if result.errors else None
        err_msg = result.errors[0].message if result.errors else None
        if not err_type and result.warnings:
            err_type = result.warnings[0].error_type
            err_msg = result.warnings[0].message

        activity = CodeActivity(
            student_name=payload.student_name or "Alex Rivera",
            activity_type="analyze",
            code_snippet=payload.code,
            is_valid=result.is_valid,
            error_type=err_type,
            error_message=err_msg,
            execution_time_ms=0.0
        )
        db.add(activity)
        db.commit()

        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Code analysis failed: {str(e)}")


@router.post("/run", response_model=CodeRunResponse)
def run_code(payload: CodeRunRequest, db: Session = Depends(get_db)):
    """Execute Python code in local isolated subprocess (localhost demo only)."""
    try:
        result = CodeRunnerService.run_code(payload.code)

        # Record activity
        is_success = (result.exit_code == 0)
        activity = CodeActivity(
            student_name=payload.student_name or "Alex Rivera",
            activity_type="run",
            code_snippet=payload.code,
            is_valid=is_success,
            exit_code=result.exit_code,
            error_type="RuntimeError" if not is_success else None,
            error_message=result.stderr if not is_success else None,
            execution_time_ms=result.execution_time_ms
        )
        db.add(activity)
        db.commit()

        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Code runner failed: {str(e)}")


@router.post("/explain", response_model=CodeExplainResponse)
async def explain_code(payload: CodeExplainRequest, db: Session = Depends(get_db)):
    """Explain Python code using Gemini or rule-based analyzer."""
    try:
        res = await AIService.explain_code(
            code=payload.code,
            topic=payload.topic or "General",
            level=payload.level or "Beginner"
        )

        activity = CodeActivity(
            student_name=payload.student_name or "Alex Rivera",
            activity_type="explain",
            code_snippet=payload.code,
            is_valid=True,
            execution_time_ms=0.0
        )
        db.add(activity)
        db.commit()

        return CodeExplainResponse(**res)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Code explanation failed: {str(e)}")


@router.post("/debug", response_model=CodeDebugResponse)
async def debug_code(payload: CodeDebugRequest, db: Session = Depends(get_db)):
    """Diagnose errors and generate suggested fixes."""
    try:
        res = await AIService.debug_code(
            code=payload.code,
            error_context=payload.error_context
        )

        activity = CodeActivity(
            student_name=payload.student_name or "Alex Rivera",
            activity_type="debug",
            code_snippet=payload.code,
            is_valid=False if res.get("bug_type") else True,
            error_type=res.get("bug_type"),
            error_message=res.get("analysis"),
            execution_time_ms=0.0
        )
        db.add(activity)
        db.commit()

        return CodeDebugResponse(**res)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Code debugging failed: {str(e)}")
