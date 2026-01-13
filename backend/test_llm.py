"""
Example usage of the LLM factory with different providers.
Run this to test your LLM configuration.
"""

import asyncio
from app.core.llm_factory import get_llm, get_cached_llm, UnsupportedLLMProviderError
from app.core.config import get_settings


async def test_llm():
    """Test the configured LLM provider."""
    settings = get_settings()
    
    print(f"\n🤖 Testing LLM Provider: {settings.llm_provider}\n")
    
    try:
        # Get LLM instance
        llm = get_cached_llm()
        
        # Test simple invocation
        print("Sending test message...")
        response = llm.invoke("Hi! Please respond with just 'Hello, I am working!'")
        
        print(f"✅ Success! Response: {response.content}\n")
        
        # Provider-specific info
        print(f"Provider: {settings.llm_provider}")
        if settings.llm_provider == "ollama":
            print(f"Model: {settings.ollama_model}")
            print(f"Base URL: {settings.ollama_base_url}")
        elif settings.llm_provider == "groq":
            print(f"Model: {settings.groq_model}")
        elif settings.llm_provider == "openai":
            print(f"Model: {settings.openai_model}")
        elif settings.llm_provider == "together":
            print(f"Model: {settings.together_model}")
        elif settings.llm_provider == "anthropic":
            print(f"Model: {settings.anthropic_model}")
            
    except UnsupportedLLMProviderError as e:
        print(f"❌ Error: {e}")
        print("\nSupported providers:")
        print("  - ollama (local)")
        print("  - groq (fast & cheap)")
        print("  - openai (high quality)")
        print("  - together (open source)")
        print("  - anthropic (claude)")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTroubleshooting:")
        print("  1. Check your .env file")
        print("  2. Verify API keys are correct")
        print("  3. Ensure Ollama is running (if using ollama)")
        print("  4. Check your internet connection")


if __name__ == "__main__":
    asyncio.run(test_llm())
