## Relevant Files

- `backend/app/schemas/chat.py` - Pydantic models for chat request/response
- `backend/app/api/v1/__init__.py` - API router registration
- `backend/app/api/v1/chat.py` - Chat endpoint implementation
- `backend/app/agents/browser_agent.py` - LangChain agent with browser tools
- `backend/app/browser/playwright_manager.py` - Playwright browser manager
- `backend/app/browser/tools.py` - Browser automation tools for LangChain
- `frontend/src/services/chat.ts` - API client for chat endpoint
- `frontend/src/App.tsx` - Main UI component (modify)
- `backend/tests/test_browser_tools.py` - Unit tests for browser tools
- `backend/tests/test_chat_api.py` - Integration tests for chat API

### Notes

- Follow PEP 8 for Python code
- Use TypeScript strict mode for frontend
- All async functions for I/O operations
- Update `plan.md` as tasks are completed

## Instructions for Completing Tasks

**IMPORTANT:** As you complete each task, check it off by changing `- [ ]` to `- [x]`.

## Tasks

- [x] 0.0 Create feature branch
    - [x] 0.1 Create and checkout new branch `git checkout -b feature/mvp-chat-system`

- [x] 1.0 Backend - Pydantic Schemas
    - [x] 1.1 Create `backend/app/schemas/chat.py`
    - [x] 1.2 Define `ChatRequest` model with `message: str` field
    - [x] 1.3 Define `ChatResponse` model with `response`, `actions_taken`, `status`, `screenshot_url`, `visited_url` fields
    - [x] 1.4 Add proper docstrings and examples

- [x] 2.0 Backend - Browser Automation Layer
    - [x] 2.1 Create `backend/app/browser/playwright_manager.py`
    - [x] 2.2 Implement `PlaywrightManager` class as async context manager
    - [x] 2.3 Add methods: `new_page()`, `close()`, handle browser lifecycle
    - [x] 2.4 Create `backend/app/browser/tools.py`
    - [x] 2.5 Implement `navigate_to(url)` tool function
    - [x] 2.6 Implement `click_element(selector)` tool function
    - [x] 2.7 Implement `type_text(selector, text)` tool function
    - [x] 2.8 Implement `get_page_content()` tool function
    - [x] 2.9 Implement `take_screenshot()` tool function
    - [x] 2.10 Add error handling and retry logic

- [x] 3.0 Backend - LangChain Agent (Simplified)
    - [x] 3.1 Create `backend/app/agents/browser_agent.py`
    - [x] 3.2 Import and configure LLM from `llm_factory.get_cached_llm()`
    - [x] 3.3 Create simple command parser (no LangChain agents due to version issues)
    - [x] 3.4 Implement `process_message(message: str)` function
    - [x] 3.5 Handle agent errors gracefully

- [x] 4.0 Backend - API Endpoint
    - [x] 4.1 Create `backend/app/api/v1/` directory
    - [x] 4.2 Create `backend/app/api/v1/__init__.py` with APIRouter
    - [x] 4.3 Create `backend/app/api/v1/chat.py`
    - [x] 4.4 Implement `POST /api/v1/chat` endpoint
    - [x] 4.5 Use ChatRequest/ChatResponse schemas
    - [x] 4.6 Call browser_agent.process_message()
    - [x] 4.7 Add error handling and status codes
    - [x] 4.8 Register router in main.py

- [x] 5.0 Frontend - API Service
    - [x] 5.1 Create `frontend/src/services/chat.ts`
    - [x] 5.2 Implement `sendMessage(message: string)` function
    - [x] 5.3 Use fetch API with proper headers
    - [x] 5.4 Add TypeScript types for request/response
    - [x] 5.5 Handle network errors

- [x] 6.0 Frontend - UI Integration (Basic - needs improvement)
    - [x] 6.1 Update `App.tsx` to import chat service
    - [x] 6.2 Replace mock response with real API call
    - [x] 6.3 Add loading state (isLoading boolean)
    - [x] 6.4 Show loading spinner while processing
    - [x] 6.5 Display actions_taken from response
    - [x] 6.6 Add error state and display errors
    - [x] 6.7 Add split-view UI with embedded iframe (WIP - needs polish)

- [x] 7.0 Testing & Verification (Manual)
    - [x] 7.1 Test browser tools individually
    - [x] 7.2 Test simple agent commands
    - [x] 7.3 Test API endpoint with curl
    - [x] 7.4 Test complete flow: "Open google.com" ✅
    - [x] 7.5 Test complete flow: "Open infobae.com" ✅
    - [x] 7.6 Test error handling with invalid URLs
    - [x] 7.7 Verify response times < 10 seconds ✅
    - [ ] 7.8 Test UI loading and error states (needs polish)

- [ ] 8.0 Documentation
    - [x] 8.1 Add docstrings to all Python functions
    - [x] 8.2 Add JSDoc comments to TypeScript functions
    - [ ] 8.3 Update plan.md with completed tasks
    - [ ] 8.4 Create usage examples in feature README

## ✅ MVP Status: FUNCTIONAL

**What works:**
- ✅ Backend API with browser automation
- ✅ Playwright controlling real browsers
- ✅ Navigation to websites
- ✅ Basic UI with iframe display

**What needs improvement (next feature):**
- 🔄 UI polish and proper layout (→ `embedded-browser-view`)
- 📝 Documentation updates
