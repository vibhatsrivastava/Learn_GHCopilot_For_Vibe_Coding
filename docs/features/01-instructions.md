# Instructions - Coding Standards and Project Context

> **TL;DR**: Instructions are Markdown files that define coding standards and project context, automatically included in all chat requests. Use for conventions, architecture decisions, and best practices.

[Home](../../README.md) > [Features](README.md) > Instructions

---

## 📖 WHAT

**Instructions** are Markdown files that encode:
- Coding standards and conventions
- Project architecture decisions
- Technology stack declarations  
- Framework-specific patterns
- Team knowledge and best practices

They are **automatically applied** to chat interactions, providing Copilot with consistent context about your project.

### Two Types

| Type | File Pattern | When Applied |
|------|-------------|--------------|
| **Always-On** | `.github/copilot-instructions.md` | Every chat request |
| **File-Based** | `*.instructions.md` with `applyTo` glob | When editing matching files |

---

## 🎯 WHY/WHEN

### Why Use Instructions?

- ✅ **Consistency**: Same conventions applied everywhere
- ✅ **Onboarding**: New team members learn standards automatically
- ✅ **Context**: Copilot understands your architecture
- ✅ **Quality**: Fewer corrections, better initial suggestions

### When to Use

| Use Case | Example |
|----------|---------|
| **Project-wide conventions** | "Always use async/await for I/O operations" |
| **Language-specific standards** | Python typing, React hooks patterns |
| **Architecture decisions** | Clean architecture layers, DDD patterns |
| **Tech stack declarations** | FastAPI + LangChain + AWS Lambda |
| **Framework patterns** | pytest fixtures, Terraform module structure |
| **Security policies** | "Never commit credentials", use environment variables |

### When NOT to Use

- ❌ **Task execution** (use Prompts or Skills instead)
- ❌ **Multi-step workflows** (use Skills instead)
- ❌ **Role-based behavior** (use Agents instead)
- ❌ **Very long documents** (keep concise, link to external docs)

---

## 🛠️ HOW

### Method 1: Generate with `/init`

```bash
# In VS Code Chat (Ctrl+I / Cmd+I):
/init

# Copilot generates .github/copilot-instructions.md based on:
# - Files in your project
# - README content
# - Detected tech stack
```

### Method 2: Create Manually

**Always-On Instructions** (`.github/copilot-instructions.md`):

```markdown
# Project: FastAPI Agentic AI Platform

## Tech Stack
- **Backend**: Python 3.11+, FastAPI, LangChain, Pydantic
- **Database**: PostgreSQL with SQLAlchemy, Alembic migrations
- **Infrastructure**: AWS Lambda, API Gateway, DynamoDB
- **Testing**: pytest, moto (AWS mocking), pytest-asyncio

## Coding Standards
- Use type hints for all function signatures
- Follow PEP 8, formatted with Black (line length: 100)
- Use async/await for all I/O operations
- Pydantic models for request/response validation
- Comprehensive docstrings (Google style)

## Architecture
- **Clean Architecture**: handlers → services → repositories
- **Dependency Injection**: FastAPI Depends()
- **Configuration**: use Pydantic Settings, 12-factor app principles
- **Error Handling**: Custom exceptions, HTTPException for APIs

## Testing Requirements
- Unit tests for all business logic (>80% coverage)
- Integration tests for API endpoints
- Use fixtures for common setup, moto for AWS mocking
```

### Method 3: File-Based Instructions

**With `applyTo` Glob**:

`.github/instructions/python-typing.instructions.md`:
```yaml
---
name: 'Python Type Hints'
description: 'Type annotation standards for Python'
applyTo: '**/*.py'
---

# Python Type Annotation Standards

## Required
- Function signatures must have type hints for all parameters and return values
- Use `typing` module types: `List`, `Dict`, `Optional`, `Union`
- For Python 3.10+, use modern syntax: `list[str]`, `dict[str, int]`

## Examples
```python
from typing import Optional

def process_data(items: list[str], limit: Optional[int] = None) -> dict[str, int]:
    """Process items and return statistics."""
    return {"count": len(items)}
```
```

### File Locations

| Scope | Location | Committed? |
|-------|----------|-----------|
| **Workspace** | `.github/copilot-instructions.md`<br/>`.github/instructions/*.instructions.md` | ✅ Yes (team-shared) |
| **User Profile** | `~/.copilot/instructions/*.instructions.md` | ❌ No (personal) |
| **Claude Compat** | `.claude/rules/*.md` | ✅ Yes |

### YAML Frontmatter Reference

```yaml
---
name: 'Display name'              # Optional, shown in Diagnostics
description: 'Short description'  # Optional, explains purpose
applyTo: '**/*.py'                # Optional, glob pattern for file matching
---
```

**Common `applyTo` Patterns**:
- `**/*.py` - All Python files
- `src/api/**/*.ts` - TypeScript in src/api/
- `**/test_*.py` - All test files
- `*.{js,ts}` - JS and TS files in root

### Verification

```bash
# Check loaded instructions:
1. Right-click Chat view → Diagnostics
2. Look under "Instructions" section
3. Verify files are loaded and no errors

# Test in Chat:
"What coding standards should I follow?"
# Check References section in response for loaded instructions
```

---

## 💡 EXAMPLES

### Example 1: Python AI Agent Development

```markdown
# AI Agent Development Standards

## Agent Architecture
- Use LangChain for orchestration
- Implement agents as classes with clear interfaces
- Separate prompt engineering from logic
- Use structured output with Pydantic

## LLM Best Practices
- Always set temperature explicitly
- Use streaming for long responses
- Implement retry logic with exponential backoff
- Log all LLM calls for debugging

## Code Example
```python
from langchain.agents import AgentExecutor
from pydantic import BaseModel

class Agent(BaseModel):
    name: str
    temperature: float = 0.7
    
    async def run(self, query: str) -> str:
        """Execute agent with proper error handling."""
        try:
            return await self._execute(query)
        except Exception as e:
            logger.error(f"Agent {self.name} failed: {e}")
            raise
```
```

### Example 2: Terraform Infrastructure Standards

```yaml
---
name: 'Terraform Standards'
applyTo: '**/*.tf'
---

# Terraform Module Standards

## Naming Conventions
- Modules: `{env}-{resource}-{purpose}` (e.g., `prod-ec2-web`)
- Variables: snake_case
- Tags: Always include `Environment`, `Project`, `ManagedBy`

## Structure
```
modules/
├── main.tf        # Resources
├── variables.tf   # Input variables
├── outputs.tf     # Output values
└── README.md      # Module documentation
```

## Best Practices
- Use remote state (S3 + DynamoDB locking)
- Pin provider versions
- Use `terraform fmt` and `tfsec` validation
- Separate environments with workspaces or directories
```

### Example 3: FastAPI REST API Design

```yaml
---
name: 'FastAPI API Design'
applyTo: 'src/api/**/*.py'
---

# FastAPI Endpoint Standards

## Structure
- One router per resource (users, posts, etc.)
- Pydantic models for request/response
- Dependency injection for database, services
- OpenAPI tags for organization

## Pattern
```python
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/users", tags=["users"])

class UserCreate(BaseModel):
    email: str
    name: str

class UserResponse(BaseModel):
    id: int
    email: str
    name: str

@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
) -> UserResponse:
    """Create a new user."""
    # Implementation
    pass
```

## Error Handling
- 400: Bad request (validation errors)
- 401: Unauthorized
- 404: Not found
- 500: Internal server error
```

---

## 🔗 SEE ALSO

**Documentation**:
- [Getting Started: What are Customizations?](../getting-started/what-are-customizations.md)
- [Choosing the Right Tool](../getting-started/decision-tree.md)
- [Prompts Documentation](02-prompts.md)

**Templates**:
- [Instruction Templates](../../templates/instructions/) - Ready-to-use files
- [Python AI Standards Template](../../templates/instructions/python-ai-standards.instructions.md)
- [Terraform Standards Template](../../templates/instructions/terraform-standards.instructions.md)

**Examples**:
- [AI Agent Project Example](../../examples/ai-agent-project/)
- [Cloud/DevOps Project Example](../../examples/cloud-devops-project/)

**Reference**:
- [Quick Reference](../reference/quick-reference.md) - Syntax cheat sheet
- [Best Practices](../reference/best-practices.md) - Recommended patterns
- [Troubleshooting](../reference/troubleshooting.md) - Common issues
