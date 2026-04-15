# Prompts - Reusable Slash Commands

> **TL;DR**: Prompts are Markdown files that create custom slash commands for repeatable tasks. Use for scaffolding, code generation, and one-time automation.

[Home](../../README.md) > [Features](README.md) > Prompts

---

## 📖 WHAT

**Prompts** are reusable task templates that appear as **slash commands** in chat. They encode:
- Scaffolding patterns (generate component, API endpoint)
- Code generation templates
- Documentation generation
- PR descriptions
- Any repeatable single-purpose task

**Key Features**:
- User inputs via `${input:varName}` placeholders
- Agent and model selection
- Tool restrictions
- Markdown references to workspace files

---

## 🎯 WHY/WHEN

### Why Use Prompts?

- ✅ **Reusability**: Define once, use many times
- ✅ **Consistency**: Same structure every time
- ✅ **Speed**: Type `/command` instead of describing task
- ✅ **Shareability**: Team uses same patterns
- ✅ **Discoverability**: Shown in `/` autocomplete menu

### When to Use

| Use Case | Example |
|----------|---------|
| **Code scaffolding** | `/scaffold-fastapi-endpoint users POST` |
| **Template generation** | `/generate-docker-compose postgres redis` |
| **Test creation** | `/generate-pytest-suite src/app.py` |
| **Documentation** | `/create-pr-description` from git diff |
| **CI/CD workflows** | `/create-github-action deploy python` |
| **Boilerplate** | `/scaffold-agent MyAgent` |

### When NOT to Use

- ❌ **Multi-step workflows** (use Skills instead)
- ❌ **External scripts/resources needed** (use Skills instead)
- ❌ **Different AI personas required** (use Agents instead)
- ❌ **Always-on context** (use Instructions instead)

### Prompts vs. Skills Decision

| Feature | Prompt | Skill |
|---------|--------|-------|
| Steps | Single interaction | Multi-step workflow |
| Resources | Text only | Scripts, templates, examples |
| Portability | VS Code only | Multi-platform (CLI, cloud) |
| Complexity | ⭐⭐ Easy | ⭐⭐⭐ Moderate |
| Use For | Quick generation | Complex automation |

---

## 🛠️ HOW

### Method 1: Generate with `/create-prompt`

```bash
# In Chat:
/create-prompt

# Describe the task:
"Generate a FastAPI endpoint with Pydantic models, error handling, and tests"

# Copilot creates the prompt file
```

### Method 2: Create Manually

**File Location**: `.github/prompts/scaffold-fastapi-endpoint.prompt.md`

```yaml
---
name: 'scaffold-fastapi-endpoint'
description: 'Generate FastAPI endpoint with validation'
argument-hint: '[resource] [method]'
agent: 'agent'
model: 'GPT-5 (copilot)'
tools: ['editFiles', 'readFiles']
---

Generate a complete FastAPI endpoint for ${input:resource} using ${input:method:GET/POST/PUT/DELETE}.

## Requirements
- Create Pydantic request and response models
- Add proper type hints
- Include error handling with HTTPException
- Add OpenAPI documentation (summary, description)
- Generate corresponding unit tests using pytest
- Follow REST conventions

## Structure
```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/${input:resource}", tags=["${input:resource}"])

class ${input:resource}Create(BaseModel):
    # TODO: Add fields

class ${input:resource}Response(BaseModel):
    id: int
    # TODO: Add fields

@router.${input:method:post}("/")
async def create_${input:resource}(data: ${input:resource}Create):
    """Create a new ${input:resource}."""
    pass
```

Place files in:
- Router: `src/api/routers/${input:resource}.py`
- Models: Update `src/api/models.py`
- Tests: `tests/api/test_${input:resource}.py`
```

### YAML Frontmatter Reference

```yaml
---
name: 'command-name'                    # Slash command (optional, defaults to filename)
description: 'Short description'       # Shown in autocomplete (optional)
argument-hint: '[arg1] [arg2]'         # Usage hint (optional)
agent: 'agent'                         # Agent to use: ask, agent, plan (optional)
model: 'GPT-5 (copilot)'              # Specific model (optional)
tools: ['editFiles', 'readFiles']      # Available tools (optional)
---
```

### Variable Substitution

| Syntax | Description | Example |
|--------|-------------|---------|
| `${input:varName}` | Required user input | `${input:componentName}` |
| `${input:varName:default}` | Input with placeholder | `${input:method:GET/POST}` |
| `${selection}` | Current editor selection | Use selected code |

### Tool References

```markdown
Use #tool:web/fetch to get content from URLs
Use #tool:terminal to run commands
Use #tool:editFiles to modify code
```

### File Locations

| Scope | Location |
|-------|----------|
| **Workspace** | `.github/prompts/*.prompt.md` |
| **User Profile** | User data folder (via settings) |
| **Custom** | Configure with `chat.promptFilesLocations` |

### Usage

```bash
# In Chat, type:
/scaffold-fastapi-endpoint users POST

# Or browse with autocomplete:
/
# Then select from list
```

### Verification

```bash
# Check available prompts:
1. Type / in Chat
2. See your custom prompts in autocomplete

# Check Diagnostics:
Right-click Chat → Diagnostics → "Prompts" section
```

---

## 💡 EXAMPLES

### Example 1: Scaffold FastAPI Endpoint

```yaml
---
name: 'scaffold-api'
description: 'Generate FastAPI REST endpoint'
argument-hint: '[resource name] [HTTP method]'
---

Create a FastAPI endpoint for **${input:resource}** using **${input:httpMethod:POST}**.

Include:
1. Pydantic request/response models
2. Router with proper HTTP method
3. Error handling (HTTPException)
4. OpenAPI tags and documentation
5. Unit tests with pytest and TestClient

File structure:
- `src/api/routers/${input:resource}.py` - Router
- `src/api/schemas.py` - Pydantic models
- `tests/api/test_${input:resource}.py` - Tests
```

**Usage**: `/scaffold-api users POST`

### Example 2: Generate Terraform Module

```yaml
---
name: 'tf-module'
description: 'Create Terraform module structure'
argument-hint: '[module name] [provider]'
---

Generate a Terraform module for **${input:moduleName}** using **${input:provider:aws}**.

Create:
1. `modules/${input:moduleName}/main.tf` - Resources
2. `modules/${input:moduleName}/variables.tf` - Input variables
3. `modules/${input:moduleName}/outputs.tf` - Outputs
4. `modules/${input:moduleName}/README.md` - Documentation

Follow standards:
- Pin provider version
- Use snake_case for variables
- Include tags: Environment, Project, ManagedBy
- Add validation for required variables
```

**Usage**: `/tf-module vpc aws`

### Example 3: Generate pytest Test Suite

```yaml
---
name: 'gen-tests'
description: 'Generate pytest tests for a module'
argument-hint: '[file path]'
tools: ['readFiles', 'editFiles']
---

Analyze **${input:filePath}** and generate comprehensive pytest tests.

Create `tests/test_${input:filePath}` with:
1. Fixtures for common setup
2. Test cases for all public functions
3. Edge cases and error scenarios
4. Mocking for external dependencies (pytest-mock)
5. Async tests if needed (pytest-asyncio)

Coverage target: >80%
```

**Usage**: `/gen-tests src/services/user_service.py`

### Example 4: Create Pull Request Description

```yaml
---
name: 'pr-desc'
description: 'Generate PR description from git diff'
tools: ['terminal']
---

Generate a pull request description based on current git changes.

Run `git diff main` and create:

## Summary
[Brief overview of changes]

## Changes
- [List key changes]
- [Organized by area]

## Testing
- [How to test]
- [Test coverage added]

## Related Issues
- Closes #[issue number]

## Checklist
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] No breaking changes (or documented)
```

**Usage**: `/pr-desc`

### Example 5: Scaffold AI Agent

```yaml
---
name: 'scaffold-agent'
description: 'Generate LangChain agent boilerplate'
argument-hint: '[agent name]'
---

Create an AI agent class for **${input:agentName}**.

Generate `src/agents/${input:agentName}.py`:

```python
from langchain.agents import AgentExecutor
from langchain.chat_models import ChatOpenAI
from pydantic import BaseModel, Field

class ${input:agentName}(BaseModel):
    """${input:agentName} agent using LangChain."""
    
    name: str = "${input:agentName}"
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    model: str = "gpt-4"
    
    async def run(self, query: str) -> str:
        """Execute agent with query."""
        llm = ChatOpenAI(model=self.model, temperature=self.temperature)
        # TODO: Add tools and agent logic
        return await self._execute(query)
```

Also create:
- `tests/agents/test_${input:agentName}.py` - Unit tests
- Update `src/agents/__init__.py` with new agent
```

**Usage**: `/scaffold-agent DataAnalyzer`

---

## 🔗 SEE ALSO

**Documentation**:
- [Getting Started: What are Customizations?](../getting-started/what-are-customizations.md)
- [Choosing the Right Tool](../getting-started/decision-tree.md)
- [Skills Documentation](03-skills.md) - For multi-step workflows
- [Instructions Documentation](01-instructions.md) - For always-on context

**Templates**:
- [Prompt Templates](../../templates/prompts/) - Ready-to-use prompts
- [FastAPI Scaffold Template](../../templates/prompts/scaffold-fastapi-endpoint.prompt.md)
- [Agent Scaffold Template](../../templates/prompts/scaffold-agent.prompt.md)

**Examples**:
- [AI Agent Project Example](../../examples/ai-agent-project/) - Complete setup
- [Cloud/DevOps Project Example](../../examples/cloud-devops-project/) - Infrastructure prompts

**Reference**:
- [Quick Reference](../reference/quick-reference.md) - Syntax cheat sheet
- [Best Practices](../reference/best-practices.md) - Recommended patterns
