import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

from app.database import init_db
from app.services.ai_service import AIService
from app.routes.tutor import router as tutor_router
from app.routes.code import router as code_router
from app.routes.quiz import router as quiz_router
from app.routes.progress import router as progress_router

# Ensure tables are initialized immediately
init_db()

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="AI Programming Tutor API",
    description="Adaptive Programming Tutor with Intelligent Code Debugging & Learning Analytics",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration for local frontend communication
allowed_origins_env = os.getenv("CORS_ORIGINS", "")
allowed_origins = [
    origin.strip()
    for origin in allowed_origins_env.split(",")
    if origin.strip()
] or [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://localhost:4173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["Health"])
def health_check():
    """Health check endpoint indicating API status and AI provider configuration."""
    is_gemini = AIService.is_gemini_active()
    return {
        "status": "ok",
        "app": "AI-Based Adaptive Programming Tutor API",
        "version": "1.0.0",
        "ai_provider": "gemini" if is_gemini else "demo",
        "ai_model": AIService.get_model() if is_gemini else "Rule-based Educational Engine (Demo Mode)",
        "gemini_configured": is_gemini
    }


# Include v1 API routes
app.include_router(tutor_router, prefix="/api/v1")
app.include_router(code_router, prefix="/api/v1")
app.include_router(quiz_router, prefix="/api/v1")
app.include_router(progress_router, prefix="/api/v1")


if __name__ == "__main__":
    import uvicorn
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("app.main:app", host=host, port=port, reload=True)
