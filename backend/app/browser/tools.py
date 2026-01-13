"""
Browser automation tools for LangChain agent.
"""
from typing import Optional
from playwright.async_api import Page, TimeoutError as PlaywrightTimeoutError
from loguru import logger


# Global page instance (will be managed by the agent)
_current_page: Optional[Page] = None


def set_current_page(page: Page):
    """Set the current page for tools to use."""
    global _current_page
    _current_page = page


async def navigate_to(url: str) -> str:
    """
    Navigate to a URL.
    
    Args:
        url: The URL to navigate to
        
    Returns:
        Success message or error
    """
    if not _current_page:
        return "Error: No browser page available"
        
    try:
        await _current_page.goto(url, wait_until="domcontentloaded", timeout=30000)
        logger.info(f"Navigated to {url}")
        return f"Successfully navigated to {url}"
    except PlaywrightTimeoutError:
        return f"Error: Timeout while navigating to {url}"
    except Exception as e:
        logger.error(f"Error navigating to {url}: {e}")
        return f"Error navigating: {str(e)}"


async def click_element(selector: str) -> str:
    """
    Click an element on the page.
    
    Args:
        selector: CSS selector for the element
        
    Returns:
        Success message or error
    """
    if not _current_page:
        return "Error: No browser page available"
        
    try:
        await _current_page.wait_for_selector(selector, timeout=10000)
        await _current_page.click(selector)
        logger.info(f"Clicked element: {selector}")
        return f"Successfully clicked element: {selector}"
    except PlaywrightTimeoutError:
        return f"Error: Element not found: {selector}"
    except Exception as e:
        logger.error(f"Error clicking {selector}: {e}")
        return f"Error clicking element: {str(e)}"


async def type_text(selector: str, text: str) -> str:
    """
    Type text into an input field.
    
    Args:
        selector: CSS selector for the input
        text: Text to type
        
    Returns:
        Success message or error
    """
    if not _current_page:
        return "Error: No browser page available"
        
    try:
        await _current_page.wait_for_selector(selector, timeout=10000)
        await _current_page.fill(selector, text)
        logger.info(f"Typed text into {selector}")
        return f"Successfully typed text into {selector}"
    except PlaywrightTimeoutError:
        return f"Error: Input field not found: {selector}"
    except Exception as e:
        logger.error(f"Error typing into {selector}: {e}")
        return f"Error typing text: {str(e)}"


async def get_page_content() -> str:
    """
    Get the text content of the current page.
    
    Returns:
        Page text content or error
    """
    if not _current_page:
        return "Error: No browser page available"
        
    try:
        content = await _current_page.text_content("body")
        logger.info("Retrieved page content")
        # Limit content length to avoid overwhelming the LLM
        return content[:2000] if content else "Page is empty"
    except Exception as e:
        logger.error(f"Error getting page content: {e}")
        return f"Error getting content: {str(e)}"


async def take_screenshot() -> str:
    """
    Take a screenshot of the current page.
    
    Returns:
        Path to screenshot or error
    """
    if not _current_page:
        return "Error: No browser page available"
        
    try:
        screenshot_path = f"/tmp/screenshot_{hash(_current_page)}.png"
        await _current_page.screenshot(path=screenshot_path)
        logger.info(f"Screenshot saved to {screenshot_path}")
        return f"Screenshot saved to {screenshot_path}"
    except Exception as e:
        logger.error(f"Error taking screenshot: {e}")
        return f"Error taking screenshot: {str(e)}"
