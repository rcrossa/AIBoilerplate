# MVP Chat System - Product Requirements Document

## Goal

Implement a complete chat flow where users can send messages through the UI, which get processed by an AI agent (llama3 via Ollama) that can execute browser automation tasks using Playwright.

**Example use case:** User types "Open google.com and search for AI news" → Agent navigates to Google, performs search, returns results.

---

## User Review Required

> [!IMPORTANT]
> **Scope for MVP**: This initial version focuses on basic chat + simple browser commands. Advanced form filling and data extraction will come in later iterations.

**Functional Scope:**
- ✅ Chat interface with real-time responses
- ✅ LangChain agent with llama3
- ✅ Basic browser navigation (open URL, click, type)
- ❌ Advanced form detection (later)
- ❌ Multi-step workflows (later)
- ❌ Session persistence across restarts (later)

---

## Proposed Changes

### Backend - API Layer

#### [NEW] [chat.py](file:///Users/robertorossa/Desktop/Desarrollo/Asistente/autocompletecv/backend/app/api/v1/chat.py)

Create REST API endpoint for chat messages:

```python
POST /api/v1/chat
{
  "message": "Open google.com and search for AI"
}

Response:
{
  "response": "I've opened google.com and searched for AI...",
  "actions_taken": ["navigate_to", "search"],
  "status": "success"
}
```

---

### Backend - LangChain Agent

#### [NEW] [browser_agent.py](file:///Users/robertorossa/Desktop/Desarrollo/Asistente/autocompletecv/backend/app/agents/browser_agent.py)

Create LangChain agent with tools for browser automation.

**Tools:**
1. `navigate_to(url)` - Navigate to URL
2. `click_element(selector)` - Click on element
3. `type_text(selector, text)` - Type into input field
4. `get_page_content()` - Extract page text
5. `take_screenshot()` - Capture screenshot

---

### Backend - Browser Automation

#### [NEW] [playwright_manager.py](file:///Users/robertorossa/Desktop/Desarrollo/Asistente/autocompletecv/backend/app/browser/playwright_manager.py)

Browser management with Playwright for async operations.

---

### Backend - Schemas

#### [NEW] [chat.py](file:///Users/robertorossa/Desktop/Desarrollo/Asistente/autocompletecv/backend/app/schemas/chat.py)

Pydantic models for request/response validation.

---

### Frontend - API Integration

#### [MODIFY] [App.tsx](file:///Users/robertorossa/Desktop/Desarrollo/Asistente/autocompletecv/frontend/src/App.tsx)

Update to call real backend API instead of mock response.

---

### Frontend - API Service

#### [NEW] [chat.ts](file:///Users/robertorossa/Desktop/Desarrollo/Asistente/autocompletecv/frontend/src/services/chat.ts)

API client for chat endpoint.

---

## Verification Plan

### Manual Testing
1. Send "Open google.com" → Verify navigation works
2. Send "Search for Python" → Verify search works
3. Send invalid URL → Verify error handling

### Success Criteria
- ✅ Complete flow works end-to-end
- ✅ Response time < 10 seconds
- ✅ Errors handled gracefully
