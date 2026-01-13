"""
Chat API endpoint.
"""
from fastapi import APIRouter, HTTPException
from loguru import logger

from app.schemas.chat import ChatRequest, ChatResponse
from app.agents.browser_agent import process_message

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Process a chat message with the browser agent.
    
    Args:
        request: Chat request with user message
        
    Returns:
        ChatResponse with agent's response and actions
    """
    try:
        logger.info(f"Processing chat message: {request.message}")
        
        # Process message with agent
        result = await process_message(request.message)
        
        return ChatResponse(**result)
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))
