"""
Playwright browser manager for async browser automation.
"""
from typing import Optional
from playwright.async_api import async_playwright, Browser, Page, Playwright
from app.core.config import get_settings


class PlaywrightManager:
    """
    Context manager for Playwright browser operations.
    
    Usage:
        async with PlaywrightManager() as manager:
            page = await manager.new_page()
            await page.goto("https://google.com")
    """
    
    def __init__(self):
        self.settings = get_settings()
        self._playwright: Optional[Playwright] = None
        self._browser: Optional[Browser] = None
        
    async def __aenter__(self):
        """Start Playwright and browser."""
        self._playwright = await async_playwright().start()
        self._browser = await self._playwright.chromium.launch(
            headless=self.settings.headless
        )
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Close browser and Playwright."""
        if self._browser:
            await self._browser.close()
        if self._playwright:
            await self._playwright.stop()
            
    async def new_page(self) -> Page:
        """
        Create a new browser page.
        
        Returns:
            Page: New Playwright page instance
        """
        if not self._browser:
            raise RuntimeError("Browser not initialized. Use context manager.")
        return await self._browser.new_page()

