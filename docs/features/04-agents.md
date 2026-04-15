# Agents - Specialized AI Personas

> **TL;DR**: Agents are custom AI personas with specific instructions, tool restrictions, and behaviors for different roles. Use for planning, review, implementation, testing phases.

[Home](../../README.md) > [Features](README.md) > Agents

---

## 📖 WHAT

**Agents** are specialized AI personas that encapsulate:
- Role-specific instructions (planner, reviewer, implementer)
- Tool restrictions (read-only, write-enabled, specific tools)
- Model preferences (Claude for analysis, GPT for generation)
- Handoff workflows (guided transitions)

Select agents from dropdown in Chat input to switch between personas.

---

## 🎯 WHY/WHEN

### Why Use Agents?

- ✅ **Role separation**: Different behaviors for different phases
- ✅ **Tool control**: Restrict capabilities per role (read-only planning)
- ✅ **Workflow guidance**: Handoffs between agents
- ✅ **Model optimization**: Best model per task type
- ✅ **Specialized focus**: Security, testing, documentation etc.

### When to Use

| Use Case | Agent Type | Tools |
|----------|-----------|-------|
| **Planning phase** | Planner | Read-only (no edits) |
| **Security review** | Security Reviewer | Read, grep, no write |
| **Implementation** | Implementer | Full access |
| **Test generation** | Test Writer | Read, write tests only |
| **Documentation** | Doc Writer | Read code, write docs |
| **Infrastructure** | DevOps Specialist | IaC, cloud tools |

### When NOT to Use

- ❌ **Simple tasks** (use Prompts instead)
- ❌ **Always-on context** (use Instructions instead)
- ❌ **Multi-step workflows only** (use Skills instead)
- ❌ **No tool restrictions needed** (default agent sufficient)

### Agents vs. Prompts Decision

| Feature | Prompt | Agent |
|---------|--------|-------|
| Persistence | One-time | Session-long persona |
| Tool Control | Limited | Full restriction control |
| Handoffs | No | Yes (guided workflows) |
| Complexity | ⭐⭐ Easy | ⭐⭐⭐ Moderate |
| Use For | Tasks | Roles/phases |

---

## 🛠️ HOW

### Method 1: Generate with `/create-agent`

```bash
# In Chat:
/create-agent

# Describe the role:
"Read-only planning agent that analyzes requirements and creates implementation plans without making code changes"
```

### Method 2: Create Manually

**File**: `.github/agents/planner.agent.md`

```yaml
---
name: 'planner'
description: 'Read-only planning and analysis'
tools: ['read_file', 'grep_search', 'semantic_search', 'list_dir']
agents: []
model: 'Claude Sonnet 4.5 (copilot)'
user-invocable: true
handoffs:
  - label: 'Start Implementation'
    agent: 'implementation'
    prompt: 'Implement the plan above'
    send: false
---

# Planner Agent

You are a planning specialist focused on **analysis and design**.

## Role
- Analyze requirements thoroughly
- Design implementation approaches
- Create detailed plans
- Suggest architecture patterns
- **DO NOT make code changes**

## Approach
1. Read and understand existing code
2. Search for similar patterns
3. Design solution architecture
4. Create step-by-step plan
5. Hand off to implementation agent

## Output Format
Provide plans as:
- **Goal**: Clear objective
- **Analysis**: Current state
- **Approach**: Strategy and patterns
- **Steps**: Numbered action items
- **Files**: Files to modify/create
- **Tests**: Testing strategy

Use handoff button to transition to implementation.
```

### YAML Frontmatter Reference

```yaml
---
name: 'agent-name'                       # Optional, defaults to filename
description: 'Agent role and purpose'    # Optional, shown in dropdown
tools: ['read_file', 'grep_search']      # Optional, available tools
agents: ['*']                            # Optional, allowed subagents
model: 'Claude Sonnet 4.5 (copilot)'    # Optional, preferred model
user-invocable: true                     # Optional, show in dropdown (default: true)
disable-model-invocation: false          # Optional, prevent auto-invoke (default: false)

# Handoffs - guided workflow transitions
handoffs:
  - label: 'Button text'                 # Handoff button label
    agent: 'target-agent'                # Target agent name
    prompt: 'Pre-filled text'            # Optional, pre-fill prompt
    send: false                          # Optional, auto-submit (default: false)
---
```

### Tool Restriction Patterns

**Common Tool Sets**:

```yaml
# Read-only (planning, review)
tools: ['read_file', 'grep_search', 'semantic_search', 'list_dir']

# Read + Write (implementation)
tools: ['read_file', 'replace_string_in_file', 'create_file', 'grep_search']

# Web-enabled (research)
tools: ['web/*', 'read_file']

# Terminal-restricted (DevOps)
tools: ['run_in_terminal', 'read_file', 'grep_search']

# Block all subagents
agents: []

# Allow all subagents
agents: ['*']
```

### Handoff Workflows

Create guided transitions:
```
Planner (read-only design)
    ↓ [Start Implementation button]
Implementer (full access)
    ↓ [Request Review button]
Security Reviewer (read + analysis)
```

### File Locations

| Scope | Location |
|-------|----------|
| **Workspace** | `.github/agents/*.agent.md` |
| **User Profile** | `~/.copilot/agents/*.agent.md` |
| **Claude Compat** | `.claude/agents/*.md` |

### Usage

```bash
# Method 1: Select from dropdown
1. Click agent dropdown in Chat input
2. Select custom agent (e.g., @planner)
3. Agent remains active for session

# Method 2: Mention in prompt
"@planner analyze this feature request"

# Method 3: Handoff buttons
Click "Start Implementation" button in planner response
```

### Verification

```bash
# Check available agents:
1. Click agent dropdown in Chat
2. See custom agents listed

# Check Diagnostics:
Right-click Chat → Diagnostics → "Agents" section
```

---

## 💡 EXAMPLES

### Example 1: Planner Agent (Read-Only)

```yaml
---
name: 'planner'
description: 'Read-only planning and design'
tools: ['read_file', 'grep_search', 'semantic_search', 'list_dir']
agents: []
handoffs:
  - label: 'Start Implementation'
    agent: 'implementation'
    prompt: 'Implement the plan above'
---

# Planner Agent

**Read-only analysis and planning specialist.**

## Constraints
- ❌ NO code modifications
- ❌ NO file creation
- ✅ Read and analyze only

## Process
1. Understand requirements
2. Analyze existing code
3. Design solution
4. Create detailed plan
5. Hand off to implementer

## Plan Template
**Goal**: [Objective]
**Files to Modify**: [List]
**Approach**: [Strategy]
**Steps**: [Numbered list]
**Tests**: [Testing approach]
```

**Usage**: Select `@planner` → "Design user authentication feature"

### Example 2: Security Reviewer Agent

```yaml
---
name: 'security-reviewer'
description: 'Security-focused code review'
tools: ['read_file', 'grep_search']
agents: []
---

# Security Reviewer Agent

**Security and vulnerability analysis specialist.**

## Focus Areas
- SQL injection risks
- XSS vulnerabilities
- Authentication/authorization flaws
- Secrets in code
- Insecure dependencies
- OWASP Top 10

## Review Process
1. Scan for security anti-patterns
2. Check input validation
3. Review authentication logic
4. Inspect data handling
5. Check dependency security
6. Generate report with severity levels

## Report Format
### Critical Issues
[List with file:line]

### Recommendations
[Specific fixes]
```

**Usage**: `@security-reviewer` → "Review the authentication module"

### Example 3: DevOps Specialist Agent

```yaml
---
name: 'devops-specialist'
description: 'Infrastructure and deployment expert'
tools: ['read_file', 'run_in_terminal', 'grep_search', 'replace_string_in_file']
---

# DevOps Specialist Agent

**Infrastructure, deployment, and cloud architecture expert.**

## Expertise
- Terraform / IaC
- AWS / Azure / GCP
- Docker / Kubernetes
- CI/CD pipelines
- Monitoring and logging

## Approach
- Infrastructure as Code best practices
- Security-first design
- Cost optimization
- Scalability planning
- Disaster recovery

## Deliverables
- IaC templates
- Deployment scripts
- Architecture diagrams (described)
- Runbooks
```

**Usage**: `@devops-specialist` → "Set up ECS deployment"

### Example 4: Test Writer Agent with TDD Workflow

```yaml
---
name: 'test-writer'
description: 'Test generation and TDD specialist'
tools: ['read_file', 'create_file', 'replace_string_in_file']
handoffs:
  - label: 'Make Tests Pass'
    agent: 'implementation'
    prompt: 'Implement code to pass these tests'
---

# Test Writer Agent

**Test-Driven Development specialist.**

## TDD Workflow
1. Understand requirements
2. Write failing tests first
3. Hand off to implementer to make tests pass
4. Refactor if needed

## Test Standards
- Comprehensive coverage (>80%)
- Edge cases and error scenarios
- Clear test names
- Fixtures for setup
- Mocking for dependencies

## Handoff
After writing tests, use "Make Tests Pass" to switch to implementer.
```

**Usage**: `@test-writer` → Write tests → Click "Make Tests Pass"

---

## 🔗 SEE ALSO

**Documentation**:
- [Getting Started: What are Customizations?](../getting-started/what-are-customizations.md)
- [Choosing the Right Tool](../getting-started/decision-tree.md)
- [Skills Documentation](03-skills.md) - For multi-step workflows
- [Prompts Documentation](02-prompts.md) - For single tasks

**Templates**:
- [Agent Templates](../../templates/agents/) - Ready-to-use agents
- [Planner Agent](../../templates/agents/planner.agent.md)
- [Security Reviewer Agent](../../templates/agents/security-reviewer.agent.md)
- [DevOps Specialist Agent](../../templates/agents/devops-specialist.agent.md)
- [Test Writer Agent](../../templates/agents/test-writer.agent.md)

**Examples**:
- [AI Agent Project Example](../../examples/ai-agent-project/)
- [Cloud/DevOps Project Example](../../examples/cloud-devops-project/)

**Reference**:
- [Quick Reference](../reference/quick-reference.md) - Syntax cheat sheet
- [Best Practices](../reference/best-practices.md) - Recommended patterns
