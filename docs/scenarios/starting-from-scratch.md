# Starting from Scratch - GitHub Copilot Customizations

> **TL;DR**: Build Copilot customizations progressively for new projects. Start with Instructions (Week 1), add Prompts (Week 2), then Skills/Agents/Hooks as needed.

[Home](../../README.md) > [Scenarios](README.md) > Starting from Scratch

---

## 🎯 Overview

When starting a new project, you have the opportunity to establish Copilot customizations from day one. This guide provides a **progressive enhancement strategy** that adds complexity only when needed.

**Timeframe**: 3-4 weeks to full customization maturity

---

## 📅 Week 1: Foundations with Instructions

### Step 1: Initialize Workspace Instructions

```bash
# Open your project in VS Code
# Press Ctrl+I (Cmd+I on Mac) to open Chat
# Type:
/init
```

This generates `.github/copilot-instructions.md` with project context.

### Step 2: Customize Generated Instructions

Edit `.github/copilot-instructions.md`:
```markdown
# Project: Agentic AI Development Platform

## Tech Stack
- **Backend**: Python 3.11+, FastAPI, LangChain
- **Infrastructure**: AWS (Lambda, S3, DynamoDB), Terraform
- **Testing**: pytest, moto (AWS mocking)

## Coding Standards
- Use type hints for all function signatures
- Follow PEP 8 with Black formatting (line length: 100)
- Async/await for all I/O operations
- Pydantic models for data validation

## Architecture
- Clean architecture: handlers → services → repositories
- Dependency injection via FastAPI
- Environment-based configuration (12-factor app)
```

### Step 3: Add File-Based Instructions (Optional)

For language-specific rules, create `.github/instructions/`:
```bash
.github/instructions/
├── python-backend.instructions.md
└── terraform-infra.instructions.md
```

See [Instructions Documentation](../features/01-instructions.md) for details.

**✅ Week 1 Checklist**:
- [ ] Run `/init` and customize instructions
- [ ] Add tech stack and architecture decisions
- [ ] Create file-based instructions if needed
- [ ] Commit `.github/copilot-instructions.md` to Git

---

## 📅 Week 2: Task Automation with Prompts

### Step 1: Identify Repeatable Tasks

Common tasks in new projects:
- Generate API endpoints
- Scaffold agent classes
- Create test templates
- Generate Terraform modules

### Step 2: Create Your First Prompt

```bash
# In Chat, type:
/create-prompt

# Describe the task:
"Generate a FastAPI endpoint with proper typing, validation, and error handling"
```

Or create manually:`.github/prompts/scaffold-fastapi-endpoint.prompt.md`
```yaml
---
name: 'scaffold-fastapi-endpoint'
description: 'Generate FastAPI endpoint with validation'
argument-hint: '[endpoint name] [method]'
---

Generate a FastAPI endpoint with:
- Pydantic request/response models
- Proper type hints
- Error handling (HTTPException)
- OpenAPI documentation
- Unit tests using pytest

Endpoint details: ${input:endpointName} using ${input:httpMethod:GET/POST/PUT/DELETE}
```

### Step 3: Use Your Prompts

```
# In Chat, type:
/scaffold-fastapi-endpoint users POST
```

See [Prompts Documentation](../features/02-prompts.md) for syntax details.

**✅ Week 2 Checklist**:
- [ ] Identify 3-5 repeatable tasks
- [ ] Create prompts for each task
- [ ] Test prompts with actual use
- [ ] Refine based on results

---

## 📅 Week 3-4: Advanced Features (As Needed)

### When to Add Skills

**Add Skills when**:
- Tasks require multiple steps (e.g., test → validate → report)
- You need external scripts or templates
- Workflows should be portable across projects

**Example**: API Integration Testing Skill

See [Skills Documentation](../features/03-skills.md) and [Skill Templates](../../templates/skills/).

### When to Add Agents

**Add Agents when**:
- You want different AI behaviors for different phases
- Tool restrictions are needed (e.g., read-only planning)
- Handoffs between phases add value (plan → implement → review)

**Example**: Planner agent → Implementer agent workflow

See [Agents Documentation](../features/04-agents.md) and [Agent Templates](../../templates/agents/).

### When to Add Hooks

**Add Hooks when**:
- Code quality enforcement is critical (auto-formatting)
- Security policies must be enforced
- Audit trails are required

**Example**: Auto-format Python with Black after edits

See [Hooks Documentation](../features/05-hooks.md) and [Hook Templates](../../templates/hooks/).

**✅ Week 3-4 Checklist**:
- [ ] Evaluate need for Skills (multi-step workflows?)
- [ ] Consider Agents (role separation needed?)
- [ ] Assess Hooks (automation required?)
- [ ] Implement only what adds clear value

---

## 🔄 Progressive Enhancement Strategy

```
Week 1: Instructions
   ↓
Week 2: + Prompts (if repeatable tasks exist)
   ↓
Week 3+: + Skills (if multi-step workflows needed)
   ↓
Week 3+: + Agents (if role separation valuable)
   ↓
Week 3+: + Hooks (if automation/governance required)
```

**Key Principle**: Add complexity only when simpler solutions are insufficient.

---

## 💼 Example: Agentic AI Python Project

### Initial Setup (Week 1)

**File Structure**:
```
my-ai-agent/
├── .github/
│   └── copilot-instructions.md
├── src/
├── tests/
└── README.md
```

**Instructions Content**: Tech stack (Python, LangChain, FastAPI), coding standards, architecture decisions

### After Week 2

**File Structure**:
```
my-ai-agent/
├── .github/
│   ├── copilot-instructions.md
│   └── prompts/
│       ├── scaffold-agent.prompt.md
│       ├── scaffold-fastapi-endpoint.prompt.md
│       └── generate-pytest-suite.prompt.md
├── src/
├── tests/
└── README.md
```

**New Capabilities**: `/scaffold-agent`, `/scaffold-fastapi-endpoint`, `/generate-pytest-suite`

### Full Maturity (Week 4)

```
my-ai-agent/
├── .github/
│   ├── copilot-instructions.md
│   ├── prompts/
│   │   ├── scaffold-agent.prompt.md
│   │   ├── scaffold-fastapi-endpoint.prompt.md
│   │   └── generate-pytest-suite.prompt.md
│   ├── skills/
│   │   └── agent-debugging/
│   │       └── SKILL.md
│   ├── agents/
│   │   ├── planner.agent.md
│   │   └── test-writer.agent.md
│   └── hooks/
│       └── format-python.json
├── src/
├── tests/
└── README.md
```

See [complete example](../../examples/ai-agent-project/) for full implementation.

---

## ⚠️ Common Pitfalls

| Mistake | Problem | Solution |
|---------|---------|----------|
| Skipping Instructions | Miss easy wins | Always start with Instructions |
| Over-engineering early | Premature complexity | Add features progressively |
| Not testing customizations | Broken templates | Test each customization immediately |
| Too much in Instructions | Context overload | Keep Instructions concise |
| Copying without customizing | Generic, not helpful | Tailor to your project specifics |

---

## 📊 Readiness Checklist

Before moving to the next level, ensure:

**Instructions → Prompts**:
- [ ] Instructions are comprehensive and tested
- [ ] You've identified 3+ repeatable tasks

**Prompts → Skills**:
- [ ] You have tasks requiring multiple steps
- [ ] External scripts/templates would help

**Skills → Agents**:
- [ ] Different AI behaviors per role add value
- [ ] Tool restrictions are beneficial

**Agents → Hooks**:
- [ ] Automation/enforcement is critical
- [ ] You understand security implications

---

## 🔗 See Also

- [Choosing the Right Tool](../getting-started/decision-tree.md) - When to use each feature
- [Feature Documentation](../features/) - Deep dives on each type
- [Templates](../../templates/) - Ready-to-use files
- [Example: AI Agent Project](../../examples/ai-agent-project/) - Complete setup

**Next**: Explore [Feature Documentation](../features/) to learn details →
