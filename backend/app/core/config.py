"""
Application configuration.
Supports multiple LLM providers: Ollama, Groq, OpenAI, Together.ai, Anthropic
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # API Settings
    app_name: str = "autocompletecv"
    environment: str = "development"
    debug: bool = True

    # Database
    database_url: str = "postgresql://user:password@localhost:5432/autocompletecv"

    # Redis
    redis_url: str = "redis://localhost:6379"

    # LLM Provider Configuration
    llm_provider: str = "ollama"  # ollama, groq, openai, together, anthropic

    # Ollama (Development - Local)
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3"

    # Groq (Production - Fast & Cheap)
    groq_api_key: str = ""
    groq_model: str = "llama-3.3-70b-versatile"

    # OpenAI (Alternative - High Quality)
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_temperature: float = 0.0

    # Together.ai (Alternative - Open Source Models)
    together_api_key: str = ""
    together_model: str = "meta-llama/Llama-3-70b-chat-hf"

    # Anthropic (Alternative - Claude)
    anthropic_api_key: str = ""
    anthropic_model: str = "claude-3-5-sonnet-20241022"
    anthropic_temperature: float = 0.0

    # Browser
    headless: bool = True
    browser_timeout: int = 30000  # milliseconds

    # CORS
    frontend_url: str = "http://localhost:5173"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
