"""
Simple browser agent without complex LangChain dependencies.
"""
from loguru import logger

from app.core.llm_factory import get_cached_llm
from app.browser import tools as browser_tools
from app.browser.playwright_manager import PlaywrightManager


async def process_message(message: str) -> dict:
    """
    Process a user message with simple LLM + browser tools.
    
    This is a simplified MVP implementation that directly calls the LLM
    and browser tools without LangChain's complex agent framework.
    
    Args:
        message: User's message/command
        
    Returns:
        dict with response, actions_taken, status, and visited_url
    """
    actions_taken = []
    response_parts = []
    visited_url = None
    
    try:
        # Get LLM
        llm = get_cached_llm()
        
        # Start browser
        async with PlaywrightManager() as manager:
            page = await manager.new_page()
            browser_tools.set_current_page(page)
            
            # Simple logic to parse and execute common commands
            message_lower = message.lower()
            
            # Check for navigation commands
            if "open" in message_lower or "navigate" in message_lower or "go to" in message_lower:
                # Extract URL
                import re
                url_match = re.search(r'https?://[^\s]+|www\.[^\s]+|[a-z]+\.(com|org|net|io|ai|co|ar)', message)
                if url_match:
                    url = url_match.group(0)
                    if not url.startswith('http'):
                        url = 'https://' + url
                    
                    # Store the visited URL
                    visited_url = url
                    
                    result = await browser_tools.navigate_to(url)
                    response_parts.append(result)
                    actions_taken.append("navigate")
                    
                    # Get page content after navigation
                    content = await browser_tools.get_page_content()
                    response_parts.append(f"Page loaded successfully! Opening in new tab...")
                else:
                    response_parts.append("I couldn't find a valid URL in your message. Please provide a URL like 'google.com' or 'https://example.com'")
            
            # Check for content extraction
            elif "content" in message_lower or "text" in message_lower or "what" in message_lower:
                content = await browser_tools.get_page_content()
                response_parts.append(f"Page content: {content[:500]}...")
                actions_taken.append("get_content")
            
            # Check for screenshot
            elif "screenshot" in message_lower or "capture" in message_lower or "image" in message_lower:
                result = await browser_tools.take_screenshot()
                response_parts.append(result)
                actions_taken.append("screenshot")
            
            # Otherwise, use LLM to understand the request
            else:
                # Create a simple prompt for the LLM
                prompt = f"""You are a browser automation assistant. The user said: "{message}"

Available actions:
- Navigate to URLs
- Get page content
- Take screenshots

Based on the user's request, provide a helpful response about what you would do.
If they want to navigate somewhere, tell them you need a specific URL.
"""
                try:
                    llm_response = await llm.ainvoke(prompt)
                    # Handle different response types
                    if hasattr(llm_response, 'content'):
                        response_parts.append(llm_response.content)
                    else:
                        response_parts.append(str(llm_response))
                except Exception as llm_error:
                    logger.warning(f"LLM call failed: {llm_error}, using fallback")
                    response_parts.append("I can help you navigate websites. Try saying 'Open google.com' or 'Navigate to https://example.com'")
                
        final_response = "\n".join(response_parts) if response_parts else "Command processed"
                
        return {
            "response": final_response,
            "actions_taken": actions_taken,
            "status": "success",
            "visited_url": visited_url
        }
        
    except Exception as e:
        logger.error(f"Error processing message: {e}", exc_info=True)
        return {
            "response": f"I encountered an error: {str(e)}. Try a simpler command like 'Open google.com'",
            "actions_taken": actions_taken,
            "status": "error",
            "visited_url": visited_url
        }
