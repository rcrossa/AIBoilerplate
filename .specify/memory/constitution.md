# Constitution

> I am the Law (Tech Stack & Rules). **Never ignore me.**

---

## 🏗️ Tech Stack

### Project Overview
**autocompletecv** is an AI-powered browser assistant (similar to Comet by Perplexity) that can navigate web pages, intelligently autocomplete forms, extract data, and interact with the user.

### Frontend
- **Framework**: React 18+ with TypeScript
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **Build Tool**: Vite
- **UI Components**: Shadcn UI or custom components

### Backend
- **Language**: Python 3.11+
- **Framework**: FastAPI
- **AI Framework**: LangChain (for agent orchestration)
- **Browser Automation**: Playwright (Python)
- **Database**: PostgreSQL with SQLAlchemy
- **Cache**: Redis (for session management)
- **LLM**: OpenAI GPT-4 or compatible models

### Infrastructure
- **Container**: Docker + Docker Compose
- **Development**: Hot reload for both frontend and backend
- **API Documentation**: FastAPI auto-generated (Swagger/ReDoc)

---

## 📏 Coding Standards

### Backend (Python)

1. **PEP 8 Compliance** — All Python code follows PEP 8
2. **Type Hints** — All functions must have type hints
3. **Async/Await** — Use async functions for I/O operations
4. **Pydantic Models** — Use Pydantic for data validation
5. **No bare `except`** — Always specify exception types

### Frontend (TypeScript)

1. **TypeScript Strict Mode** — `"strict": true` in tsconfig
2. **No `any`** — Use proper types or `unknown`
3. **Functional Components** — Use hooks, no class components
4. **ESLint + Prettier** — Code must pass linting

### Naming Conventions

| Context | Type | Convention | Example |
|---------|------|------------|---------|
| Python | Files | snake_case | `browser_agent.py` |
| Python | Classes | PascalCase | `BrowserAgent` |
| Python | Functions | snake_case | `extract_form_data()` |
| Python | Constants | SCREAMING_SNAKE | `MAX_RETRIES` |
| React | Components | PascalCase | `ChatInterface.tsx` |
| React | Hooks | camelCase + use prefix | `useBrowserSession` |
| React | Utils | camelCase | `formatMessage.ts` |

### Project Structure

```
autocompletecv/
├── backend/
│   ├── app/
│   │   ├── agents/          # LangChain agents
│   │   ├── browser/         # Playwright automation
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── api/             # FastAPI routes
│   │   ├── core/            # Config, dependencies
│   │   └── main.py          # FastAPI app
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── hooks/           # Custom hooks
│   │   ├── services/        # API clients
│   │   ├── types/           # TypeScript types
│   │   └── App.tsx
│   └── package.json
└── docker-compose.yml
```

---

## 🚫 Forbidden Patterns

### Backend
1. **No synchronous blocking calls** — Use async for I/O
2. **No hardcoded API keys** — Use environment variables
3. **No `print()` debugging** — Use proper logging (loguru)
4. **No SQL string concatenation** — Use SQLAlchemy or parameterized queries

### Frontend
1. **No `console.log` in production** — Remove before commit
2. **No inline styles** — Use Tailwind classes
3. **No `// @ts-ignore`** — Fix type issues properly
4. **No sensitive data in localStorage** — Use secure session storage

---

## ✅ Required Patterns

### AI Agent Patterns
1. **Structured Output** — Use Pydantic models for LLM responses
2. **Error Recovery** — Agents must handle failures gracefully
3. **User Confirmation** — Ask before executing destructive actions
4. **Session Persistence** — Save browser state for resumption

### Browser Automation
1. **Headless by Default** — Use headed mode only for debugging
2. **Wait for Elements** — Always wait for elements before interaction
3. **Screenshot on Error** — Capture screenshots when automation fails
4. **Rate Limiting** — Respect website rate limits

### API Design
1. **RESTful Conventions** — Follow REST principles
2. **Versioned APIs** — `/api/v1/` prefix
3. **Pagination** — Limit large responses
4. **Error Responses** — Consistent error format

---

## 🔒 Security Rules

1. **Sanitize all inputs** — Validate and sanitize user inputs
2. **Secure browser context** — Isolate browser sessions per user
3. **API key rotation** — Support key rotation without downtime
4. **CORS configuration** — Whitelist frontend origin only
5. **No credential logging** — Never log API keys or passwords
6. **Content Security Policy** — Implement CSP headers

---

## 📝 Documentation Requirements

1. **Docstrings** — All Python functions must have docstrings
2. **API Documentation** — FastAPI auto-docs for all endpoints
3. **Agent Prompts** — Document all LangChain agent prompts
4. **Setup Guide** — Clear README with setup instructions
5. **Feature PRDs** — Use `.specify/features/` for new features

---

## 🧪 Testing Requirements

| Type | Coverage Target | Tool |
|------|-----------------|------|
| Backend Unit Tests | 70%+ | pytest |
| Frontend Unit Tests | 60%+ | Vitest |
| Integration Tests | Critical paths | pytest + Playwright |
| E2E Tests | Happy paths | Playwright |

---

## 🤖 AI Agent Guidelines

1. **Clear Instructions** — Agent prompts must be explicit and detailed
2. **Tool Descriptions** — All LangChain tools must have clear descriptions
3. **Fallback Behavior** — Define what to do when LLM fails
4. **Cost Monitoring** — Track token usage and costs
5. **Model Selection** — Use GPT-4 for reasoning, GPT-3.5 for simple tasks

---

*This constitution is non-negotiable. All code must comply.*
