# Quick Reference - GitHub Copilot Customizations

> **TL;DR**: Single-page syntax cheat sheet for all Copilot customization types. Bookmark this for quick lookups.

[Home](../../README.md) > [Reference](README.md) > Quick Reference

---

## 📁 File Locations

| Type | Workspace Location | User Profile Location |
|------|-------------------|----------------------|
| **Instructions** | `.github/copilot-instructions.md`<br/>`.github/instructions/*.instructions.md` | `~/.copilot/instructions/` |
| **Prompts** | `.github/prompts/*.prompt.md` | User data folder |
| **Skills** | `.github/skills/*/SKILL.md` | `~/.copilot/skills/` |
| **Agents** | `.github/agents/*.agent.md` | `~/.copilot/agents/` |
| **Hooks** | `.github/hooks/*.json` | `~/.copilot/hooks/` |

---

## 📝 YAML Frontmatter Syntax

### Instructions (.instructions.md)
```yaml
---
name: 'Python Standards'
description: 'Coding conventions for Python'
applyTo: '**/*.py'
---
```

### Prompts (.prompt.md)
```yaml
---
name: 'scaffold-component'
description: 'Generate a React component'
argument-hint: '[component name]'
agent: 'agent'
model: 'GPT-5 (copilot)'
tools: ['editFiles', 'web/*']
---
```

### Skills (SKILL.md)
```yaml
---
name: 'api-testing'
description: 'Run API integration tests'
argument-hint: '[test file] [options]'
user-invocable: true
disable-model-invocation: false
---
```

### Agents (.agent.md)
```yaml
---
name: 'planner'
description: 'Read-only planning mode'
tools: ['read_file', 'grep_search']
agents: ['*']
model: 'Claude Sonnet 4.5 (copilot)'
user-invocable: true
handoffs:
  - label: 'Start Implementation'
    agent: 'implementation'
    prompt: 'Implement the plan'
---
```

### Hooks (hooks/*.json)
```json
{
  "hooks": {
    "PostToolUse": [
      {
        "type": "command",
        "command": "black .",
        "timeout": 30
      }
    ]
  }
}
```

---

## 🎯 Common Commands

| Command | Description |
|---------|-------------|
| `/init` | Generate workspace instructions |
| `/create-instruction` | Create instruction file |
| `/create-prompt` | Create prompt file |
| `/create-skill` | Create skill |
| `/create-agent` | Create custom agent |
| `/create-hook` | Create hook configuration |
| `/<prompt-name>` | Run custom prompt |
| `/<skill-name>` | Run custom skill |

---

## 🔧 Variable Substitution (Prompts)

| Syntax | Description | Example |
|--------|-------------|---------|
| `${input:varName}` | User input variable | `${input:componentName}` |
| `${input:varName:placeholder}` | With placeholder text | `${input:path:Enter file path}` |
| `${selection}` | Current editor selection | Use selected code |

---

## 🛠️ Tool References

Reference tools in customization files:
```markdown
Use #tool:web/fetch to fetch web pages
Use #tool:terminal to run commands
Use #tool:editFiles to edit code
```

---

## 🔗 Markdown Links (in customizations)

```markdown
See [config file](../../config/app.json) for settings
Reference the [API docs](https://api.example.com)
Check [utils.py](../utils/helpers.py) for helpers
```

---

## 🎭 Agent Tool Patterns

| Tool List | Effect |
|-----------|--------|
| `tools: ['read_file', 'grep_search']` | Only allow these tools |
| `tools: ['web/*']` | Allow all web tools |
| `agents: ['*']` | Allow all subagents |
| `agents: []` | Block all subagents |

---

## ⏰ Hook Lifecycle Events

| Event | Fires When |
|-------|-----------|
| `SessionStart` | New session begins |
| `UserPromptSubmit` | User submits prompt |
| `PreToolUse` | Before tool executes |
| `PostToolUse` | After tool completes |
| `PreCompact` | Before context compaction |
| `SubagentStart` | Subagent spawns |
| `SubagentStop` | Subagent completes |
| `Stop` | Session ends |

---

## 📤 Hook Input/Output

**Common Input (stdin)**:
```json
{
  "timestamp": "2026-04-15T10:30:00.000Z",
  "hookEventName": "PreToolUse",
  "tool_name": "editFiles",
  "tool_input": {}
}
```

**Common Output (stdout)**:
```json
{
  "continue": true,
  "stopReason": "Validation failed",
  "systemMessage": "Warning message"
}
```

---

## ⚙️ VS Code Settings

```json
{
  "chat.useCustomizationsInParentRepositories": true,
  "github.copilot.chat.organizationCustomAgents.enabled": true,
  "chat.instructionsFilesLocations": [".github/instructions/"],
  "chat.promptFilesLocations": [".github/prompts/"],
  "chat.skillsLocations": [".github/skills/"],
  "chat.agentFilesLocations": [".github/agents/"],
  "chat.hookFilesLocations": [".github/hooks/"]
}
```

---

## 🚨 Common Glob Patterns (applyTo)

| Pattern | Matches |
|---------|---------|
| `**/*.py` | All Python files |
| `src/**` | Everything under src/ |
| `**/test_*.py` | All test files |
| `src/api/**/*.ts` | TypeScript in src/api/ |
| `*.{js,ts}` | JS and TS files in root |

---

## 🔍 Diagnostics & Troubleshooting

**View Loaded Customizations**:
1. Right-click Chat view
2. Select "Diagnostics"
3. Check loaded files and errors

**Test Customization Loading**:
```
1. Type / in chat
2. See available prompts/skills
3. Check agent dropdown for custom agents
```

---

## 📊 Quick Decision Guide

| Need | Use |
|------|-----|
| Standards/conventions | Instructions |
| Repeatable task | Prompt |
| Multi-step workflow | Skill |
| Different personas | Agent |
| Lifecycle automation | Hook |

---

## 🔗 See Also

- [Feature Documentation](../features/) - Detailed guides for each type
- [Best Practices](best-practices.md) - Recommended patterns
- [Troubleshooting](troubleshooting.md) - Common issues
- [FAQ](faq.md) - Frequently asked questions

---

**Print this page or bookmark for quick reference!**
