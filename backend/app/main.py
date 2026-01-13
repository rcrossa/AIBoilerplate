"""
FastAPI main application for autocompletecv.

An AI-powered browser assistant for intelligent form filling and web automation.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.llm_factory import get_cached_llm, UnsupportedLLMProviderError
from app.api.v1 import chat

app = FastAPI(
    title="autocompletecv API",
    description="AI-powered browser assistant for intelligent form filling",
    version="0.1.0",
)

# Get settings
settings = get_settings()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat.router, prefix="/api/v1", tags=["chat"])


@app.get("/")
async def root():
    """Root endpoint - health check."""
    return {
        "message": "autocompletecv API is running",
        "version": "0.1.0",
        "status": "healthy",
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/api/v1/llm-info")
async def llm_info():
    """Get current LLM provider information."""
    try:
        llm = get_cached_llm()
        model_name = "unknown"
        
        if settings.llm_provider == "ollama":
            model_name = settings.ollama_model
        elif settings.llm_provider == "groq":
            model_name = settings.groq_model
        elif settings.llm_provider == "openai":
            model_name = settings.openai_model
        elif settings.llm_provider == "together":
            model_name = settings.together_model
        elif settings.llm_provider == "anthropic":
            model_name = settings.anthropic_model
            
        return {
            "provider": settings.llm_provider,
            "model": model_name,
            "status": "configured",
        }
    except UnsupportedLLMProviderError as e:
        return {
            "provider": settings.llm_provider,
            "status": "error",
            "error": str(e),
        }
    except Exception as e:
        return {
            "provider": settings.llm_provider,
            "status": "error",
            "error": str(e),
        }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
