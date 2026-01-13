"""
Pydantic schemas for chat API.
"""
from typing import List, Optional
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """
    Request model for chat endpoint.
    
    Example:
        {
            "message": "Open google.com and search for AI news"
        }
    """
    message: str = Field(..., min_length=1, description="User message to process")


class ChatResponse(BaseModel):
    """
    Response model for chat endpoint.
    
    Example:
        {
            "response": "I've opened google.com and searched for AI news...",
            "actions_taken": ["navigate_to", "type_text", "click"],
            "status": "success",
            "screenshot_url": "/screenshots/abc123.png",
            "visited_url": "https://google.com"
        }
    """
    response: str = Field(..., description="Agent response message")
    actions_taken: List[str] = Field(default_factory=list, description="List of actions performed")
    status: str = Field(..., description="Status of the request (success, error, partial)")
    screenshot_url: Optional[str] = Field(None, description="URL to screenshot if available")
    visited_url: Optional[str] = Field(None, description="URL that was visited (to open in new tab)")
