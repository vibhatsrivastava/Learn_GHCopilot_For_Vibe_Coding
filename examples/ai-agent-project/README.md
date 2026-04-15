# AI Agent Project Example

Complete AI agent application demonstrating Copilot customizations for Python/AI development.

> [← Back to Examples](../README.md)

---

## Overview

This project demonstrates a production-ready AI agent application with comprehensive GitHub Copilot customizations.

**Stack**: Python 3.11+, FastAPI, LangChain, PostgreSQL, Redis, Docker

## What You'll Learn

- Python development best practices with AI/ML
- FastAPI API design and implementation
- LangChain agent patterns and debugging
- Database integration and testing
- Security hardening for AI applications
- Comprehensive testing strategies
- CI/CD for AI applications

## Project Structure

```
ai-agent-project/
├── .github/
│   ├── copilot/
│   │   ├── instructions/
│   │   │   ├── python-ai-standards.instructions.md
│   │   │   ├── python-testing.instructions.md
│   │   │   ├── api-design.instructions.md
│   │   │   └── security.instructions.md
│   │   ├── prompts/
│   │   │   ├── scaffold-fastapi-endpoint.prompt.md
│   │   │   ├── scaffold-agent.prompt.md
│   │   │   └── generate-pytest-suite.prompt.md
│   │   ├── skills/
│   │   │   ├── api-integration-testing/
│   │   │   │   ├── SKILL.md
│   │   │   │   └── test_template.py
│   │   │   └── agent-debugging/
│   │   │       ├── SKILL.md
│   │   │       └── debug_utils.py
│   │   ├── agents/
│   │   │   ├── planner.agent.md
│   │   │   ├── security-reviewer.agent.md
│   │   │   └── test-writer.agent.md
│   │   └── hooks/
│   │       ├── format-python.json
│   │       └── security-scan.json
│   └── workflows/
│       ├── ci.yml
│       └── deploy.yml
├── src/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── endpoints/
│   │   │   ├── users.py
│   │   │   ├── agents.py
│   │   │   └── chat.py
│   │   └── middleware/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── base_agent.py
│   │   ├── customer_support_agent.py
│   │   └── tools/
│   │       ├── database_tool.py
│   │       ├── email_tool.py
│   │       └── search_tool.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── conversation.py
│   │   └── message.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── agent_service.py
│   │   └── database_service.py
│   └── utils/
│       ├── __init__.py
│       ├── logging.py
│       └── monitoring.py
├── tests/
│   ├── unit/
│   │   ├── test_agents.py
│   │   ├── test_tools.py
│   │   └── test_services.py
│   ├── integration/
│   │   ├── test_api.py
│   │   └── test_agent_flow.py
│   └── e2e/
│       └── test_complete_workflow.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Key Features

### 1. FastAPI Backend
**File**: `src/api/main.py`

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.endpoints import users, agents, chat
from src.utils.logging import setup_logging

app = FastAPI(
    title="AI Agent API",
    description="Production-ready AI agent application",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(agents.router, prefix="/api/agents", tags=["agents"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
```

### 2. LangChain Agent
**File**: `src/agents/customer_support_agent.py`

```python
from langchain.agents import create_openai_functions_agent, AgentExecutor
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from src.agents.tools import database_tool, email_tool, search_tool

class CustomerSupportAgent:
    """AI agent for customer support."""
    
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4", temperature=0)
        self.tools = [database_tool, email_tool, search_tool]
        
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a helpful customer support agent.
            
            Your responsibilities:
            1. Help customers with their questions
            2. Look up order information in the database
            3. Send emails when needed
            4. Search knowledge base for solutions
            
            Always be polite and professional."""),
            ("user", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad")
        ])
        
        agent = create_openai_functions_agent(self.llm, self.tools, self.prompt)
        self.executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            max_iterations=5
        )
    
    async def process_request(self, user_input: str) -> str:
        """Process customer support request."""
        result = await self.executor.ainvoke({"input": user_input})
        return result["output"]
```

### 3. Database Integration
**File**: `src/services/database_service.py`

```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from src.models import Base
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://user:pass@localhost/db")

engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

async def get_db():
    """Dependency for database sessions."""
    async with AsyncSessionLocal() as session:
        yield session

async def init_db():
    """Initialize database tables."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
```

### 4. Comprehensive Testing
**File**: `tests/integration/test_agent_flow.py`

```python
import pytest
from httpx import AsyncClient
from src.api.main import app

@pytest.mark.asyncio
class TestAgentFlow:
    """Integration tests for agent workflows."""
    
    async def test_complete_support_flow(self, client: AsyncClient):
        """Test complete customer support workflow."""
        # 1. User asks question
        response = await client.post("/api/chat", json={
            "message": "Where is my order #12345?"
        })
        assert response.status_code == 200
        data = response.json()
        
        # 2. Agent looks up order
        assert "order" in data["response"].lower()
        
        # 3. Agent provides helpful response
        assert len(data["response"]) > 50
```

## Copilot Customizations

### Instructions Applied

#### Python AI Standards
**File**: `.github/copilot/instructions/python-ai-standards.instructions.md`

Teaches Copilot:
- Python 3.11+ features and type hints
- Asynchronous programming patterns
- LangChain agent design patterns
- Error handling for AI applications
- Token usage optimization
- Prompt engineering best practices

#### API Design
**File**: `.github/copilot/instructions/api-design.instructions.md`

Enforces:
- RESTful API principles
- Pydantic validation models
- Error response formats
- Authentication/authorization patterns
- API documentation standards  

### Prompts Available

#### Scaffold API Endpoint
```bash
# Usage in Copilot chat:
/scaffold-fastapi-endpoint OrderAPI

# Generates:
# - Router with CRUD operations
# - Pydantic models
# - Database queries
# - Tests
```

#### Generate Test Suite
```bash
# Usage:
/generate-pytest-suite src/api/endpoints/users.py

# Generates:
# - Unit tests
# - Integration tests
# - Fixtures
# - Mocks
```

### Skills Configured

#### API Integration Testing
Workflow:
1. Validates API configuration
2. Loads test suite
3. Executes tests with reporting
4. Analyzes results
5. Generates detailed report

#### Agent Debugging
Workflow:
1. Analyzes agent configuration
2. Enables tracing
3. Profiles performance
4. Generates debug report with recommendations

### Agents Available

#### Security Reviewer
Checks for:
- SQL injection vulnerabilities
- Authentication/authorization issues
- Sensitive data exposure
- Input validation problems

#### Test Writer
Generates:
- Unit tests with mocks
- Integration tests
- Async test patterns
- Parametrized test cases

## Setup Instructions

### 1. Prerequisites
```bash
# Install Python 3.11+
python --version

# Install PostgreSQL
brew install postgresql

# Install Redis
brew install redis
```

### 2. Environment Setup
```bash
# Clone repository (example structure)
git clone https://github.com/yourusername/ai-agent-project
cd ai-agent-project

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 3. Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit configuration
vim .env
```

```.env
DATABASE_URL=postgresql+asyncpg://user:pass@localhost:5432/agentdb
REDIS_URL=redis://localhost:6379/0
OPENAI_API_KEY=sk-...
SECRET_KEY=your-secret-key-here
```

### 4. Database Setup
```bash
# Start PostgreSQL
brew services start postgresql

# Create database
createdb agentdb

# Run migrations
alembic upgrade head
```

### 5. Run Application
```bash
# Start development server
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000

# In another terminal, run tests
pytest tests/ -v --cov=src
```

### 6. Test Copilot Customizations
```bash
# Open in VS Code
code .

# Try customizations:
# 1. Edit src/api/endpoints/users.py → See instructions applied
# 2. Type "/scaffold-" in Copilot chat → See prompts
# 3. Save Python file → See formatting hooks
# 4. Run security scan → See security-reviewer agent
```

## Docker Deployment

```bash
# Build image
docker build -t ai-agent-api .

# Run with docker-compose
docker-compose up -d

# Check logs
docker-compose logs -f api

# Run tests in container
docker-compose exec api pytest tests/
```

## CI/CD Pipeline

GitHub Actions workflow runs:
1. Linting (Black, isort, flake8, mypy)
2. Security scanning (Bandit, Safety)
3. Unit tests
4. Integration tests
5. Coverage reporting
6. Docker build
7. Deployment to staging/production

## Monitoring & Observability

- **Logs**: Structured JSON logs via Python logging
- **Metrics**: Prometheus metrics exposed at `/metrics`
- **Tracing**: OpenTelemetry integration
- **Alerts**: CloudWatch alarms for errors and latency

## Results & Impact

### Before Customizations
- API development: 4-6 hours per endpoint
- Test coverage: 60%
- Security issues: 3-5 per sprint
- Code review: 2+ hours per PR

### After Customizations
- API development: 1-2 hours per endpoint (60% faster)
- Test coverage: 85-90%
- Security issues: 0-1 per sprint (80% reduction)
- Code review: 30-45 minutes per PR (65% faster)

## Next Steps

1. **Study Code**: Review source files in `src/`
2. **Examine Customizations**: Check `.github/copilot/`
3. **Run Tests**: Execute test suite
4. **Adapt**: Modify for your use case
5. **Deploy**: Use as template for your AI projects

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [LangChain Documentation](https://python.langchain.com)
- [Pydantic Documentation](https://docs.pydantic.dev)
- [pytest Documentation](https://docs.pytest.org)

---

**← Previous:** [Examples Overview](../README.md)  
**→ Next:** [Cloud DevOps Example](../cloud-devops-project/README.md)
