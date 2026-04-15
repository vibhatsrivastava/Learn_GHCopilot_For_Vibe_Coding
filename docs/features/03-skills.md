# Skills - Multi-Step Portable Workflows

> **TL;DR**: Skills are folders containing SKILL.md plus scripts/templates for complex multi-step workflows. Portable across VS Code, CLI, and cloud agents.

[Home](../../README.md) > [Features](README.md) > Skills

---

## 📖 WHAT

**Skills** are portable, self-contained folders that encode specialized multi-step capabilities:
- Instructions for complex workflows
- Scripts and executables
- Template files
- Example data
- Referenced documentation

Based on [Agent Skills open standard](https://agentskills.io/), they work across VS Code, Copilot CLI, and cloud agents.

### Directory Structure

```
.github/skills/
└── api-integration-testing/       # Directory name MUST match 'name' field
    ├── SKILL.md                   # Required - skill definition
    ├── test_template.py           # Optional - scripts
    ├── config.json                # Optional - configuration
    └── examples/                  # Optional - example files
        └── sample_api_test.py
```

### Progressive Loading

Skills use **3-phase loading** to minimize context:
1. **Discovery**: Load `name` and `description` (shown in `/` menu)
2. **Instructions**: Load SKILL.md body when invoked or matched
3. **Resources**: Load additional files only when referenced in SKILL.md

---

## 🎯 WHY/WHEN

### Why Use Skills?

- ✅ **Multi-step workflows**: Complex tasks with multiple phases
- ✅ **Portability**: Same skill works in VS Code, CLI, cloud
- ✅ **Resource inclusion**: Bundle scripts, templates, examples
- ✅ **Team knowledge**: Document specialized processes
- ✅ **Progressive loading**: Efficient context management

### When to Use

| Use Case | Example |
|----------|---------|
| **Multi-step testing** | Setup → Run tests → Validate → Report |
| **Deployment workflows** | Build → Test → Deploy → Verify |
| **Debugging processes** | Collect logs → Analyze → Suggest fixes |
| **Code analysis** | Scan → Report → Recommend changes |
| **Data migration** | Export → Transform → Validate → Import |

### When NOT to Use

- ❌ **Single-step tasks** (use Prompts instead)
- ❌ **Always-on context** (use Instructions instead)
- ❌ **Just different personas** (use Agents instead)
- ❌ **Simple code generation** (use Prompts instead)

### Skills vs. Prompts Decision

| Feature | Prompt | Skill |
|---------|--------|-------|
| Complexity | Single step | Multi-step |
| Resources | Text only | Scripts, templates, files |
| Portability | VS Code | VS Code, CLI, cloud |
| Context | All at once | Progressive loading |
| Use For | Quick tasks | Complex workflows |

---

## 🛠️ HOW

### Method 1: Generate with `/create-skill`

```bash
# In Chat:
/create-skill

# Describe the capability:
"Multi-step API integration testing workflow that validates endpoints, runs tests, and generates reports"
```

### Method 2: Create Manually

**Step 1: Create Directory**

Directory name MUST match the `name` field in YAML:
```bash
mkdir -p .github/skills/api-integration-testing
```

**Step 2: Create SKILL.md**

`.github/skills/api-integration-testing/SKILL.md`:
```yaml
---
name: 'api-integration-testing'
description: 'Run multi-step API integration tests with reporting'
argument-hint: '[API base URL] [test suite]'
user-invocable: true
disable-model-invocation: false
---

# API Integration Testing Skill

This skill performs comprehensive API integration testing.

## Workflow

### Step 1: Validate API Configuration
- Check API base URL accessibility
- Verify authentication credentials
- Test connection

### Step 2: Run Test Suite
Use the [test template](test_template.py) as a starting point:
- Load test cases from `${input:testSuite:tests/api/}`
- Execute tests with proper error handling
- Collect results

### Step 3: Generate Report
- Summarize pass/fail statistics
- Highlight failing tests with details
- Suggest fixes for common failures

### Step 4: Cleanup
- Clear temporary data
- Reset state

## Usage
Invoke with: `/api-integration-testing https://api.example.com tests/integration/`

## Example Test Script
See [example test](examples/sample_api_test.py) for reference.
```

**Step 3: Add Resources (Optional)**

Add referenced files:
- `test_template.py`
- `examples/sample_api_test.py`
- `config.json`

Only files **referenced in SKILL.md** are loaded into context.

### YAML Frontmatter Reference

```yaml
---
name: 'skill-name'                       # Required - MUST match directory name
description: 'What the skill does'       # Required - max 1024 chars
argument-hint: '[arg] [options]'         # Optional - usage hint
user-invocable: true                     # Optional - show in / menu (default: true)
disable-model-invocation: false          # Optional - prevent auto-load (default: false)
---
```

### Invocation Control

| user-invocable | disable-model-invocation | Behavior |
|----------------|-------------------------|----------|
| `true` (default) | `false` (default) | Appears in `/` menu, auto-loadable |
| `false` | `false` | Hidden from menu, auto-loadable |
| `true` | `true` | Appears in `/` menu only, no auto-load |
| `false` | `true` | Disabled |

**Use Cases**:
- `user-invocable: false` - Background knowledge skills
- `disable-model-invocation: true` - Manual-only execution

### File Locations

| Scope | Location |
|-------|----------|
| **Workspace** | `.github/skills/*/SKILL.md` |
| **User Profile** | `~/.copilot/skills/*/SKILL.md` |
| **Claude Compat** | `.claude/skills/*/SKILL.md` |
| **Custom** | Configure with `chat.skillsLocations` |

### Usage

```bash
# Method 1: Slash command
/api-integration-testing https://api.example.com tests/

# Method 2: Auto-invoked by Copilot
"Run API integration tests for the users endpoint"
# Copilot matches and invokes skill automatically
```

### Verification

```bash
# Check available skills:
1. Type / in Chat
2. See skills in autocomplete

# Check Diagnostics:
Right-click Chat → Diagnostics → "Skills" section
```

---

## 💡 EXAMPLES

### Example 1: API Integration Testing

**Directory**: `.github/skills/api-integration-testing/`

**SKILL.md**:
```yaml
---
name: 'api-integration-testing'
description: 'Comprehensive API testing with validation and reporting'
---

# API Integration Testing

## Steps
1. **Validate**: Check API availability
2. **Execute**: Run test suite
3. **Report**: Generate detailed results
4. **Suggest**: Recommend fixes for failures

Use [test template](test_template.py) for structure.
```

**test_template.py**:
```python
import requests
import pytest

def test_api_endpoint(base_url: str, endpoint: str):
    """Template for API endpoint testing."""
    response = requests.get(f"{base_url}{endpoint}")
    assert response.status_code == 200
    assert "id" in response.json()
```

**Usage**: `/api-integration-testing https://api.example.com`

### Example 2: Agent Debugging Workflow

**Directory**: `.github/skills/agent-debugging/`

**SKILL.md**:
```yaml
---
name: 'agent-debugging'
description: 'Debug AI agent failures with log analysis'
argument-hint: '[agent name] [log file]'
---

# Agent Debugging Skill

Debug AI agent issues systematically.

## Workflow
1. **Collect Logs**: Parse agent execution logs
2. **Analyze Errors**: Identify failure patterns
3. **Check Prompts**: Review prompt templates
4. **Suggest Fixes**: Recommend improvements

## Common Issues
- Token limits exceeded
- Rate limiting
- Malformed responses
- Timeout errors

See [debug checklist](debug_checklist.md).
```

**Usage**: `/agent-debugging DataAnalyzer logs/agent.log`

### Example 3: Cloud Deployment

**Directory**: `.github/skills/cloud-deployment/`

**SKILL.md**:
```yaml
---
name: 'cloud-deployment'
description: 'Deploy application to AWS with validation'
argument-hint: '[environment] [region]'
---

# Cloud Deployment Skill

Multi-step AWS deployment with validation.

## Steps
1. **Pre-flight**: Validate configuration and credentials
2. **Build**: Create deployment package
3. **Test**: Run pre-deployment tests
4. **Deploy**: Deploy to ${input:environment:staging}
5. **Verify**: Run smoke tests
6. **Rollback**: Auto-rollback on failure

Use [deploy script](deploy.sh) and [config](config.json).

## Rollback
On failure, automatically reverts to previous version.
```

**deploy.sh**:
```bash
#!/bin/bash
set -e

ENV=$1
REGION=${2:-us-east-1}

echo "Deploying to $ENV in $REGION..."
# Deployment logic
```

**Usage**: `/cloud-deployment staging us-west-2`

---

## 🔗 SEE ALSO

**Documentation**:
- [Getting Started: What are Customizations?](../getting-started/what-are-customizations.md)
- [Choosing the Right Tool](../getting-started/decision-tree.md)
- [Prompts Documentation](02-prompts.md) - For single-step tasks
- [Agents Documentation](04-agents.md) - For different personas

**Templates**:
- [Skill Examples](../../templates/skills/) - Ready-to-use skills
- [API Testing Skill](../../templates/skills/api-integration-testing/)
- [Agent Debugging Skill](../../templates/skills/agent-debugging/)
- [Cloud Deployment Skill](../../templates/skills/cloud-deployment/)

**Standards**:
- [Agent Skills Specification](https://agentskills.io/) - Open standard

**Examples**:
- [AI Agent Project Example](../../examples/ai-agent-project/)
- [Cloud/DevOps Project Example](../../examples/cloud-devops-project/)

**Reference**:
- [Quick Reference](../reference/quick-reference.md) - Syntax cheat sheet
- [Best Practices](../reference/best-practices.md) - Recommended patterns
