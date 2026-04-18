# Getting Started with Spec-Driven Development

> **Master the art of specification-first development with AI assistance to build high-quality software faster**

[Home](../../README.md) > [Getting Started](README.md) > Spec-Driven Development

---

## 📋 What is Spec-Driven Development?

Spec-Driven Development (SDD) flips traditional software development on its head. Instead of code being the primary artifact, **specifications become executable** — directly generating working implementations rather than just guiding them.

### Traditional Approach ❌
```
Idea → Code → Debug → Requirements Emerge → Refactor → More Code → Technical Debt
```

### Spec-Driven Approach ✅
```
Idea → Specification → Clarification → Plan → Tasks → Implementation → Validation
```

---

## 🎯 Why Spec-Driven Development?

### Problems SDD Solves

**1. Miscommunication Between Stakeholders**
> Without clear specifications, teams make different assumptions:
> - PM thinks "notifications" means per-channel toggles
> - Backend builds a single on/off switch  
> - Frontend assumes OS integration
> - Designer mocks something requiring major refactoring

**2. AI Code Generation Gaps**
> "Vibe coding" with AI creates technical debt:
> - Code becomes the de-facto specification
> - Requirements emerge through iteration
> - Hard to maintain, evolve, and debug
> - Difficult to explore alternative implementations

**3. Lost Context Over Time**
> Critical decisions trapped in:
> - Scattered email threads
> - Outdated documentation
> - Someone's head (who left the company)

### Benefits of SDD

| Benefit | Impact |
|---------|--------|
| **Shared Context** | Everyone agrees on the "what" and "why" before coding |
| **AI Guardrails** | Specifications steer AI agents to the right solution |
| **Multi-Variant Exploration** | Easily generate multiple implementations (Rust vs. Go, different UX patterns) |
| **Living Documentation** | Specs evolve alongside code, not static artifacts |
| **Faster Onboarding** | New team members understand intent, not just code |
| **Reduced Rework** | Surface misunderstandings early (keystrokes vs. sprints) |

---

## 🛠️ The Spec-Driven Development Workflow

### Core Phases

```mermaid
graph TD
    A[1. Constitution] --> B[2. Specification]
    B --> C[3. Clarification]
    C --> D[4. Planning]
    D --> E[5. Tasks]
    E --> F[6. Analysis]
    F --> G[7. Implementation]
    G --> H{Quality Gates}
    H -->|Pass| I[Done]
    H -->|Fail| J[Review & Fix]
    J --> F
```

### 1. Constitution — Establish Principles

**Purpose**: Define non-negotiable project standards before any development  
**Tools**: GitHub Copilot with SDD customizations

Create governing principles that guide all development:
- Code quality standards
- Testing requirements (e.g., TDD with 80% coverage)
- User experience consistency
- Performance requirements
- Security policies
- Technology stack constraints

**Example Constitution Prompt**:
```
/speckit.constitution Create principles focused on:
- Python FastAPI with type hints and comprehensive docstrings
- Test-driven development with pytest (minimum 80% coverage)
- OpenAPI-first API design with Pydantic validation
- Security-first approach (authentication, rate limiting)
- Performance targets (< 200ms API response times)
```

### 2. Specification — Define What to Build

**Purpose**: Describe *what* you want and *why*, not the technical implementation  
**Tools**: `/speckit.specify` command

Focus on:
- User stories and scenarios
- Acceptance criteria
- Constraints and requirements
- What success looks like

**Example Specification Prompt**:
```
/speckit.specify Build a task management API for developer teams.

Requirements:
- Users can create projects and assign tasks to team members
- Tasks have status (To Do, In Progress, Done), priority, and due dates
- Real-time notifications when tasks are assigned or updated
- Export project data to CSV or JSON
- RESTful API following OpenAPI 3.0 standards

Constraints:
- Must support 1000+ concurrent users
- Response times < 200ms for core operations
- SQLite for development, PostgreSQL for production
- Must integrate with existing OAuth2 authentication
```

**Generated Artifact**: `specs/<feature-name>/spec.md`

### 3. Clarification — Resolve Ambiguities

**Purpose**: Surface assumptions and fill knowledge gaps before planning  
**Tools**: `/speckit.clarify` command

The AI agent asks targeted questions to uncover:
- Unclear requirements
- Missing edge cases
- Conflicting assumptions
- Technical constraints

**Example Clarification Dialog**:
```
Agent: For task notifications, should users receive:
a) Email notifications only
b) In-app notifications only  
c) Both email and in-app with user preferences
d) Webhook integration for external tools

Agent: When a task is deleted, should we:
a) Hard delete immediately
b) Soft delete with 30-day retention
c) Require admin approval for deletion
d) Archive with full history preservation
```

**Generated Artifact**: Updates to `spec.md` with clarifications

### 4. Planning — Choose the How

**Purpose**: Define technical implementation strategy and architecture  
**Tools**: `/speckit.plan` command

Specify:
- Technology stack and frameworks
- Architecture patterns and structure
- Database schema and models
- API contracts (OpenAPI specs)
- Deployment strategy
- Integration points

**Example Planning Prompt**:
```
/speckit.plan

Tech Stack:
- Python 3.11+ with FastAPI and Pydantic
- PostgreSQL with SQLAlchemy ORM
- Redis for caching and task queues
- OAuth2 with JWT tokens
- Docker containerization

Architecture:
- Layered architecture (routes → services → repositories)
- API-first with OpenAPI 3.0 spec generation
- Event-driven notifications using Redis pub/sub
- Repository pattern for data access
- Dependency injection for testability

Database:
- Users, Projects, Tasks, TaskAssignments tables
- Many-to-many relationship between users and projects
- Soft deletes with deleted_at timestamp
- Indexes on frequently queried fields
```

**Generated Artifact**: `specs/<feature-name>/plan.md`

### 5. Tasks — Break Down into Steps

**Purpose**: Generate actionable task list for implementation  
**Tools**: `/speckit.tasks` command

Creates atomic, testable tasks like:
- T001: Create database models for User, Project, Task
- T002: Write migration scripts with Alembic
- T003: Generate OpenAPI specification
- T004: Implement user authentication endpoints
- T005: Write pytest test suite for authentication
- T006: Create CRUD endpoints for projects
- And so on...

**Generated Artifact**: `specs/<feature-name>/tasks.md`

### 6. Analysis — Verify Consistency

**Purpose**: Cross-check specifications, plan, and tasks for gaps  
**Tools**: `/speckit.analyze` command

Validates:
- All spec requirements mapped to tasks
- No orphaned tasks (not linked to requirements)
- Technical plan aligns with specifications
- Acceptance criteria are testable
- Dependencies are correct

**Generated Artifact**: Analysis report with findings

### 7. Implementation — Execute Tasks

**Purpose**: Build working code from specifications and tasks  
**Tools**: `/speckit.implement` command

The AI agent:
- Reads specifications, plan, and tasks
- Generates code following established patterns
- Creates tests alongside implementation (TDD)
- Updates documentation
- Validates against acceptance criteria

**Generated Artifacts**: Working code, tests, documentation

---

## 🚀 Quick Start: Your First SDD Project

### Prerequisites
1. Install [Specify CLI](https://github.com/github/spec-kit):
   ```bash
   uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
   ```

2. Verify installation:
   ```bash
   specify --version
   specify check
   ```

3. Have an AI agent configured (GitHub Copilot, Claude, Cursor, etc.)

### Step-by-Step Tutorial

#### Step 1: Initialize Project with SDD Support
```bash
# Create new project
specify init my-api-project --ai copilot

# Or initialize in existing project
cd my-existing-project
specify init . --ai copilot
```

This creates:
- `.specify/` folder with templates and scripts
- `.github/prompts/` with SDD slash commands
- `constitution.md` for project principles

#### Step 2: Establish Constitution (2-5 minutes)
```
/speckit.constitution Create principles for a Python FastAPI project:
- Type hints and comprehensive documentation
- TDD with pytest (80% coverage minimum)
- OpenAPI 3.0 API-first design
- SQLAlchemy with PostgreSQL
- Security-first (OAuth2, rate limiting, input validation)
```

**Review**: Check `.specify/memory/constitution.md` and adjust as needed

#### Step 3: Create Specification (10-15 minutes)
```
/speckit.specify Build a bookmark manager API for developers.

Features:
- Save bookmarks with URL, title, tags, notes
- Organize bookmarks into collections
- Full-text search across bookmarks
- Export/import bookmarks (JSON, HTML)
- Browser extension integration via REST API
- Share collections with other users

Requirements:
- RESTful API with OpenAPI 3.0 spec
- Support 10,000+ bookmarks per user
- Search results < 100ms
- Tag-based filtering and autocomplete
```

**Review**: Check `specs/<feature>/spec.md` for completeness

#### Step 4: Clarify Ambiguities (5-10 minutes)
```
/speckit.clarify
```

Answer the AI's questions about:
- Authentication mechanism
- Data retention policies
- Search implementation (full-text vs. simple)
- Sharing permissions
- Rate limiting strategy

#### Step 5: Create Technical Plan (10-15 minutes)
```
/speckit.plan

Stack:
- Python 3.11, FastAPI, Pydantic
- PostgreSQL with full-text search (pg_trgm)
- Redis for caching search results
- Docker + Docker Compose
- OAuth2 + JWT authentication

Architecture:
- Layered: routes → services → repositories
- OpenAPI spec auto-generated from Pydantic models
- Background tasks with Celery for imports/exports
- Repository pattern with dependency injection
```

**Review**: Check `specs/<feature>/plan.md`

#### Step 6: Generate Tasks (5 minutes)
```
/speckit.tasks
```

**Review**: Check `specs/<feature>/tasks.md` for task breakdown

#### Step 7: Analyze Consistency (2-3 minutes)
```
/speckit.analyze
```

Fix any reported gaps or inconsistencies.

#### Step 8: Implement (Variable time)
```
/speckit.implement
```

The AI will:
- Create project structure
- Generate database models
- Write API endpoints
- Create comprehensive tests
- Generate OpenAPI spec
- Add documentation

**Review**: Test the generated code, run tests, verify against spec

---

## 🔗 Integrating SDD with TDD

Spec-Driven Development and Test-Driven Development are **highly complementary**:

### Combined Workflow

```mermaid
graph LR
    A[Write Spec] --> B[Generate Test Scaffolds]
    B --> C[Write Failing Tests - RED]
    C --> D[Implement Minimal Code - GREEN]
    D --> E[Refactor - REFACTOR]
    E --> F{All Acceptance Criteria Met?}
    F -->|No| C
    F -->|Yes| G[Update Spec if Needed]
```

### SDD + TDD Process

1. **Spec First**: Write acceptance criteria in specification
2. **Test Scaffolds**: Generate test templates from spec (using Copilot)
3. **Red Phase**: Write failing tests based on acceptance criteria
4. **Green Phase**: Implement minimal code to pass tests
5. **Refactor Phase**: Improve code while tests remain green
6. **Validate**: Ensure all spec requirements have test coverage
7. **Iterate**: Update spec if requirements evolve, regenerate tests

### Example: SDD + TDD for Authentication

**1. Specification (SDD)**:
```markdown
## User Authentication

### Acceptance Criteria
- AC1: Users can register with email and password
- AC2: Passwords must be hashed with bcrypt
- AC3: Login returns JWT token valid for 24 hours
- AC4: Invalid credentials return 401 Unauthorized
- AC5: JWT tokens include user ID and role
```

**2. Generate Test Scaffold** (Copilot Prompt):
```
/generate-pytest-suite Generate tests for user authentication
based on the specification in specs/auth/spec.md
```

**3. Write Failing Tests (TDD Red)**:
```python
# tests/test_auth.py
import pytest
from app.services.auth import AuthService

def test_user_registration_creates_account(auth_service):
    # Arrange
    email = "test@example.com"
    password = "SecurePass123!"
    
    # Act
    user = auth_service.register(email, password)
    
    # Assert
    assert user.email == email
    assert user.password != password  # Should be hashed
    assert bcrypt.checkpw(password.encode(), user.password.encode())

def test_login_with_valid_credentials_returns_token(auth_service):
    # Arrange
    user = create_test_user(email="test@example.com", password="Pass123")
    
    # Act
    token = auth_service.login("test@example.com", "Pass123")
    
    # Assert
    assert token is not None
    decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    assert decoded["user_id"] == user.id
    assert "exp" in decoded

def test_login_with_invalid_credentials_raises_unauthorized(auth_service):
    # Arrange
    create_test_user(email="test@example.com", password="Pass123")
    
    # Act & Assert
    with pytest.raises(UnauthorizedException):
        auth_service.login("test@example.com", "WrongPassword")
```

**4. Implement Minimal Code (TDD Green)**:
```python
# app/services/auth.py
class AuthService:
    def register(self, email: str, password: str) -> User:
        hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        user = User(email=email, password=hashed_password.decode())
        db.session.add(user)
        db.session.commit()
        return user
    
    def login(self, email: str, password: str) -> str:
        user = User.query.filter_by(email=email).first()
        if not user or not bcrypt.checkpw(password.encode(), user.password.encode()):
            raise UnauthorizedException("Invalid credentials")
        
        payload = {
            "user_id": user.id,
            "role": user.role,
            "exp": datetime.utcnow() + timedelta(hours=24)
        }
        return jwt.encode(payload, SECRET_KEY, algorithm="HS256")
```

**5. Refactor (TDD Refactor)**:
- Extract password hashing to separate utility
- Add password strength validation
- Improve error messages
- Add logging

**6. Validate Against Spec**:
- ✅ AC1: Registration implemented
- ✅ AC2: Bcrypt hashing applied
- ✅ AC3: JWT token with 24-hour expiration
- ✅ AC4: 401 on invalid credentials
- ✅ AC5: Token includes user_id and role

---

## 🧩 SDD with GitHub Copilot Customizations

Enhance SDD workflow with Copilot customizations:

### Instructions for SDD Standards
Create `.github/instructions/spec-driven-standards.instructions.md`:
```markdown
---
description: "Spec-driven development standards for API projects"
applyTo: "**/*.py"
---

# Spec-Driven Development Standards

## API Implementation from Specifications
1. Always reference the OpenAPI spec in `specs/<feature>/openapi.yaml`
2. Generate Pydantic models from spec schemas
3. Validate all request/response against spec
4. Include spec reference in endpoint docstrings
5. Update spec when adding new endpoints

## Test Coverage from Acceptance Criteria
1. Map each acceptance criteria (AC) to test functions
2. Name tests: `test_<ac_description>`
3. Include AC reference in test docstrings
4. Achieve 100% coverage of acceptance criteria
```

### Prompts for SDD Tasks
Create `.github/prompts/generate-spec-tests.prompt.md`:
```markdown
---
description: "Generate comprehensive test suite from specification"
---

# Generate Tests from Specification

Generate a complete pytest test suite based on the specification at:
`specs/{{ feature }}/spec.md`

Requirements:
1. Create one test per acceptance criteria
2. Use AAA pattern (Arrange-Act-Assert)
3. Include fixtures for common setup
4. Add positive and negative test cases
5. Include edge cases mentioned in spec
6. Use parametrize for data-driven tests
7. Reference AC numbers in test docstrings

Output:
- `tests/test_{{ feature }}.py` with all tests
- `tests/conftest.py` with shared fixtures
```

### Skills for End-to-End SDD
Create `.github/skills/spec-to-implementation/SKILL.md`:
```markdown
---
name: spec-to-implementation
description: "Complete workflow from specification to tested implementation"
---

# Spec to Implementation Skill

Complete end-to-end workflow:

1. Validate specification exists at `specs/<feature>/spec.md`
2. Generate OpenAPI spec from specification
3. Create Pydantic models from OpenAPI schemas
4. Generate test scaffolds from acceptance criteria
5. Implement API endpoints with proper validation
6. Run tests and ensure all pass
7. Generate API documentation
8. Update CHANGELOG with feature

## Prerequisites
- Specification file with acceptance criteria
- Technical plan defining tech stack
- Database migrations (if needed)

## Execution
```bash
python .github/skills/spec-to-implementation/execute.py --feature <feature-name>
```
```

### Agents for SDD Validation
Create `.github/agents/spec-validator.agent.md`:
```markdown
---
name: spec-validator
description: "Validate implementation against specifications"
tools: ["read", "search"]
---

# Specification Validator Agent

Validate that implementation matches specifications.

## Responsibilities
1. Read specification acceptance criteria
2. Identify corresponding test files
3. Verify each AC has test coverage
4. Check OpenAPI spec matches implementation
5. Validate error handling meets spec
6. Report gaps and inconsistencies

## Validation Process
- Read `specs/<feature>/spec.md`
- Locate implementation in `app/`
- Locate tests in `tests/`
- Compare acceptance criteria to test coverage
- Verify API contracts match OpenAPI spec
- Report findings with specific line references
```

---

## 📚 Additional Resources

### Spec-Kit Documentation
- [Official Repository](https://github.com/github/spec-kit)
- [Complete Methodology Guide](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- [Supported AI Agents](https://github.github.io/spec-kit/reference/integrations.html)
- [Developer Blog Post](https://developer.microsoft.com/blog/spec-driven-development-spec-kit)

### API-First Development
- [OpenAPI 3.0 Specification](https://swagger.io/specification/)
- [API Design Patterns](https://swagger.io/resources/articles/best-practices-in-api-design/)
- [Contract-First API Development](https://apihandyman.io/api-design-tips-and-tricks-getting-started-with-api-design/)

### Integration with This Repository
- [TDD with Copilot](../features/test-driven-development.md)
- [Combining SDD + TDD Scenario](../scenarios/sdd-tdd-integration.md)
- [SDD Templates](../../templates/spec-driven/)
- [Example SDD Project](../../examples/spec-driven-api/)

---

## 🎯 Next Steps

1. **Install Specify CLI**: Follow [Download & Install](https://speckit.org/#download)
2. **Try the Quick Start**: Build bookmark manager API using SDD workflow above
3. **Explore Templates**: Browse [SDD templates](../../templates/spec-driven/) for your stack
4. **Read Integration Guide**: Learn [SDD + TDD combination](../scenarios/sdd-tdd-integration.md)
5. **Study Examples**: Review [complete SDD project](../../examples/spec-driven-api/)

**Ready to build better software faster? Start with `/speckit.constitution`! 🚀
