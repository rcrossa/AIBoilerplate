"""
LLM Factory - Create LLM instances based on configuration.
Supports multiple providers: Ollama, Groq, OpenAI, Together.ai, Anthropic
"""

from typing import Any
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_community.llms import Ollama
from langchain_core.language_models import BaseLanguageModel

from app.core.config import get_settings


class UnsupportedLLMProviderError(Exception):
    """Raised when an unsupported LLM provider is specified."""
    pass


def get_llm() -> BaseLanguageModel:
    """
    Create and return an LLM instance based on settings.
    
    Returns:
        BaseLanguageModel: Configured LLM instance
        
    Raises:
        UnsupportedLLMProviderError: If provider is not supported
        
    Examples:
        >>> llm = get_llm()
        >>> response = llm.invoke("Hello, how are you?")
    """
    settings = get_settings()
    provider = settings.llm_provider.lower()

    if provider == "ollama":
        return _create_ollama_llm(settings)
    elif provider == "groq":
        return _create_groq_llm(settings)
    elif provider == "openai":
        return _create_openai_llm(settings)
    elif provider == "together":
        return _create_together_llm(settings)
    elif provider == "anthropic":
        return _create_anthropic_llm(settings)
    else:
        raise UnsupportedLLMProviderError(
            f"Unsupported LLM provider: {provider}. "
            f"Supported: ollama, groq, openai, together, anthropic"
        )


def _create_ollama_llm(settings: Any) -> Ollama:
    """
    Create Ollama LLM instance (local).
    Best for: Development, privacy, no API costs
    """
    return Ollama(
        base_url=settings.ollama_base_url,
        model=settings.ollama_model,
        temperature=0.0,
    )


def _create_groq_llm(settings: Any) -> ChatOpenAI:
    """
    Create Groq LLM instance (fast, cheap).
    Best for: Production with speed priority, cost-effective
    """
    return ChatOpenAI(
        base_url="https://api.groq.com/openai/v1",
        api_key=settings.groq_api_key,
        model=settings.groq_model,
        temperature=0.0,
    )


def _create_openai_llm(settings: Any) -> ChatOpenAI:
    """
    Create OpenAI LLM instance (high quality).
    Best for: Production with quality priority, complex reasoning
    """
    return ChatOpenAI(
        api_key=settings.openai_api_key,
        model=settings.openai_model,
        temperature=settings.openai_temperature,
    )


def _create_together_llm(settings: Any) -> ChatOpenAI:
    """
    Create Together.ai LLM instance (open source models).
    Best for: Open source preference, cost-effective, variety of models
    """
    return ChatOpenAI(
        base_url="https://api.together.xyz/v1",
        api_key=settings.together_api_key,
        model=settings.together_model,
        temperature=0.0,
    )


def _create_anthropic_llm(settings: Any) -> ChatAnthropic:
    """
    Create Anthropic LLM instance (Claude).
    Best for: Long context, precise instruction following, safety
    """
    return ChatAnthropic(
        api_key=settings.anthropic_api_key,
        model=settings.anthropic_model,
        temperature=settings.anthropic_temperature,
    )


# Cached LLM instance to avoid recreating on every request
_llm_instance = None


def get_cached_llm() -> BaseLanguageModel:
    """
    Get cached LLM instance to avoid recreating on every request.
    
    Returns:
        BaseLanguageModel: Cached LLM instance
    """
    global _llm_instance
    if _llm_instance is None:
        _llm_instance = get_llm()
    return _llm_instance


def reset_llm_cache():
    """
    Reset the cached LLM instance.
    Useful when changing providers or configuration.
    """
    global _llm_instance
    _llm_instance = None
