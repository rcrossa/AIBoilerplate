# 🤖 autocompletecv

An AI-powered browser assistant (similar to Comet by Perplexity) that intelligently navigates web pages, autocompletes forms, extracts data, and interacts with you when needed.

---

## 🎯 What is autocompletecv?

**autocompletecv** is your personal AI assistant for web automation. Just tell it what you need, and it will:

- 🔍 **Navigate web pages** intelligently
- ✍️ **Autocomplete forms** with your data
- 🧠 **Understand context** to know where to get information
- 💬 **Ask you** when it needs clarification
- ✅ **Confirm actions** before important operations

**Example use cases:**
- "Fill out this job application with my CV data"
- "Complete this contact form with my business info"
- "Extract all product prices from this page"
- "Fill in my shipping address on this checkout page"

---

## 🏗️ Tech Stack

### Backend
- **Python 3.11+** with FastAPI
- **LangChain** for AI agent orchestration
- **Playwright** for browser automation
- **PostgreSQL** for data persistence
- **Redis** for session management

### Frontend
- **React 18+** with TypeScript
- **Vite** for fast development
- **Tailwind CSS** for styling
- **Zustand** for state management

### AI
- **OpenAI GPT-4** or compatible models
- **Structured outputs** with Pydantic
- **Context-aware** form filling

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL
- Redis
- Docker (optional but recommended)

### Installation

```bash
# Clone the repository
cd autocompletecv

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Install Playwright browsers
playwright install

# Frontend setup
cd ../frontend
npm install

# Environment variables
cp backend/.env.example backend/.env
# Edit backend/.env with your OpenAI API key and database credentials
```

### Running the Application

**Option 1: Docker (Recommended)**
```bash
docker-compose up
```

**Option 2: Manual**

Terminal 1 - Backend:
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

Terminal 2 - Frontend:
```bash
cd frontend
npm run dev
```

Access the application at: `http://localhost:5173`

---

## 📚 Project Structure

```
autocompletecv/
├── .agents/                    # AI agent personas and skills
│   ├── sub-agents/            # Specialized AI agents
│   └── skills/                # Reusable knowledge modules
├── .specify/                  # Project governance
│   ├── memory/
│   │   ├── constitution.md   # Tech stack and rules
│   │   └── plan.md           # Current tasks and sprint
│   └── features/             # Feature documentation (PRDs, tasks)
├── backend/
│   ├── app/
│   │   ├── agents/           # LangChain AI agents
│   │   ├── browser/          # Playwright automation
│   │   ├── models/           # Database models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── api/              # FastAPI routes
│   │   └── main.py           # FastAPI application
│   └── tests/
├── frontend/
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── hooks/            # Custom hooks
│   │   ├── services/         # API clients
│   │   └── App.tsx
│   └── package.json
├── AGENTS.md                  # Entry point for AI assistants
├── GEMINI.md                  # Gemini CLI configuration
├── .cursorrules               # Cursor IDE configuration
└── docker-compose.yml
```

---

## 🎭 Working with AI Agents

This project uses the **Universal Context Architecture** pattern. All AI coding assistants (Cursor, Claude, Gemini, etc.) read from a single source of truth.

### Quick Commands

**Create a new feature:**
```
@.agents/sub-agents/project-manager.md
I want to add [feature description]
```

**Implement backend code:**
```
@.agents/sub-agents/ultra-think.md
Implement task X from the [feature-name] PRD
```

**Get help:**
```
Read AGENTS.md to understand the project structure
```

See [GUIA_USO_BOILERPLATE.md](./GUIA_USO_BOILERPLATE.md) for detailed workflow examples.

---

## 🔧 Configuration

### Backend Environment Variables

```env
# .env file in backend/
OPENAI_API_KEY=your_openai_api_key
DATABASE_URL=postgresql://user:password@localhost:5432/autocompletecv
REDIS_URL=redis://localhost:6379
ENVIRONMENT=development
```

### Frontend Environment Variables

```env
# .env file in frontend/
VITE_API_URL=http://localhost:8000
```

---

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test

# E2E tests
cd backend
pytest tests/e2e/
```

---

## 📖 Documentation

- **[AGENTS.md](./AGENTS.md)** - Start here for AI-assisted development
- **[constitution.md](./.specify/memory/constitution.md)** - Tech stack and coding standards
- **[plan.md](./.specify/memory/plan.md)** - Current sprint and tasks
- **[GUIA_USO_BOILERPLATE.md](./GUIA_USO_BOILERPLATE.md)** - How to use the AI boilerplate

---

## 🛣️ Roadmap

### MVP (Week 1-2)
- [x] Project setup
- [ ] Basic AI agent with form detection
- [ ] Playwright browser automation
- [ ] Simple chat interface

### V1.0 (Week 3-4)
- [ ] Intelligent form field mapping
- [ ] User data management
- [ ] Session persistence
- [ ] Error handling and recovery

### Future
- [ ] Browser extension version
- [ ] Multi-browser support
- [ ] Advanced data extraction
- [ ] Custom automation workflows

---

## 🤝 Contributing

This is a personal project, but suggestions are welcome!

1. Create a feature PRD using the project-manager agent
2. Follow the constitution.md coding standards
3. Write tests for new features
4. Update documentation

---

## 📝 License

MIT License - See [LICENSE](./LICENSE) for details

---

## 💡 Inspiration

Inspired by [Comet by Perplexity](https://www.perplexity.ai/hub/blog/introducing-comet) - bringing AI-powered browser assistance to personal use.

---

**Built with ❤️ using the [Universal Context Architecture](https://github.com/yokharian/AIBoilerplate)**
