# Hooks - Lifecycle Automation

> **TL;DR**: Hooks are shell commands executed at AI lifecycle events for deterministic automation. Use for code quality gates, security policies, and audit trails. Advanced feature - use with caution.

[Home](../../README.md) > [Features](README.md) > Hooks

---

## ⚠️ ADVANCED FEATURE WARNING

**Hooks execute with VS Code permissions.** Review carefully before using:
- Can run any shell command
- Access your file system
- Execute scripts
- Potentially block all operations

**Recommended**: Start with Instructions/Prompts/Skills before using Hooks.

---

## 📖 WHAT

**Hooks** are automation that runs at specific AI lifecycle points:
- **PreToolUse**: Before Copilot uses a tool (can block)
- **PostToolUse**: After tool succeeds (can validate)
- **SessionStart**: When session begins
- **UserPromptSubmit**: When user sends prompt
- **PreCompact**: Before context compaction
- **SubagentStart/Stop**: When subagents spawn/complete
- **Stop**: When session ends

Execute shell commands for:
- Auto-formatting (Black, Prettier)
- Security scanning (Bandit, tfsec)
- Quality checks (lint, type checking)
- Approval workflows (require confirmation)
- Audit logging (track all operations)

---

## 🎯 WHY/WHEN

### Why Use Hooks?

- ✅ **Deterministic automation**: Guaranteed execution
- ✅ **Policy enforcement**: Block unsafe operations
- ✅ **Quality gates**: Auto-format, lint, validate
- ✅ **Audit trails**: Log all tool invocations
- ✅ **Integration**: Run external tools automatically

### When to Use

| Use Case | Event | Example |
|----------|-------|---------|
| **Auto-formatting** | PostToolUse | Black, isort after Python edits |
| **Security scanning** | PostToolUse | Bandit, tfsec after changes |
| **Block dangerous ops** | PreToolUse | Prevent production deploys |
| **Require approvals** | PreToolUse | Ask before file deletions |
| **Audit logging** | PreToolUse | Log all tool uses |
| **Validation** | PostToolUse | Run tests after edits |
| **Cleanup** | Stop | Clean temp files at end |

### When NOT to Use

- ❌ **AI-driven workflows** (use Skills or Agents instead)
- ❌ **Complex decision logic** (use Agents instead)
- ❌ **One-time tasks** (use Prompts instead)
- ❌ **Always-on context** (use Instructions instead)
- ⚠️ **Uncertain about safety** (don't use until confident)

---

## 🛠️ HOW

### Method 1: Generate with `/create-hook`

```bash
# In Chat:
/create-hook

# Describe automation:
"Auto-format Python files with Black and isort after every edit"
```

### Method 2: Create Manually

**File**: `.github/hooks/format-python.json`

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "type": "command",
        "command": "black . && isort .",
        "windows": "powershell -Command \"black . ; isort .\"",
        "cwd": ".",
        "env": {
          "PYTHONPATH": "src"
        },
        "timeout": 30
      }
    ]
  }
}
```

### Configuration Format

```json
{
  "hooks": {
    "EventName": [
      {
        "type": "command",                           // Required: always "command"
        "command": "default command",                // Default for Linux/Mac
        "windows": "powershell command",             // Windows override (optional)
        "linux": "./script-linux.sh",                // Linux override (optional)
        "osx": "./script-mac.sh",                    // macOS override (optional)
        "cwd": "scripts",                            // Working directory (optional)
        "env": { "KEY": "value" },                   // Environment variables (optional)
        "timeout": 30                                // Timeout in seconds (default: 30)
      }
    ]
  }
}
```

### Lifecycle Events

| Event | Fires When | Common Uses |
|-------|-----------|-------------|
| `SessionStart` | Session begins | Initialize, validate setup |
| `UserPromptSubmit` | User sends prompt | Audit, inject context |
| `PreToolUse` | Before tool executes | Block, approve, validate |
| `PostToolUse` | After tool succeeds | Format, lint, test |
| `PreCompact` | Before context shrinks | Export important data |
| `SubagentStart` | Subagent spawns | Track nested calls |
| `SubagentStop` | Subagent completes | Aggregate results |
| `Stop` | Session ends | Cleanup, generate reports |

### Input/Output Protocol

**Input (stdin JSON)**:
```json
{
  "timestamp": "2026-04-15T10:30:00.000Z",
  "cwd": "/workspace/path",
  "hookEventName": "PreToolUse",
  "tool_name": "editFiles",
  "tool_input": { "filePath": "src/main.py" }
}
```

**Output (stdout JSON)**:
```json
{
  "continue": true,                        // false to stop
  "stopReason": "Validation failed",       // When continue: false
  "systemMessage": "Warning: formatting recommended"
}
```

### Exit Codes

| Code | Meaning | Behavior |
|------|---------|----------|
| `0` | Success | Parse stdout JSON, continue |
| `2` | Blocking error | Stop, show error to model |
| Other | Warning | Show to user, continue |

### File Locations

| Scope | Location |
|-------|----------|
| **Workspace** | `.github/hooks/*.json` |
| **User Profile** | `~/.copilot/hooks/*.json` |
| **Claude Compat** | `.claude/settings.json` |
| **Custom** | Configure with `chat.hookFilesLocations` |

### Verification

```bash
# Check hooks:
cat .github/hooks/*.json

# Test hook manually:
echo '{"hookEventName":"PostToolUse"}' | your-hook-script.sh

# View in Diagnostics:
Right-click Chat → Diagnostics → "Hooks" section
```

---

## 💡 EXAMPLES

### Example 1: Auto-Format Python (PostToolUse)

**File**: `.github/hooks/format-python.json`

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "type": "command",
        "command": "command -v black >/dev/null 2>&1 && black --line-length 100 . || echo 'Black not installed'",
        "windows": "powershell -Command \"if (Get-Command black -ErrorAction SilentlyContinue) { black --line-length 100 . } else { Write-Output 'Black not installed' }\"",
        "timeout":30
      }
    ]
  }
}
```

**Behavior**: After any file edit, runs Black formatter automatically.

### Example 2: Security Scan (PostToolUse)

**File**: `.github/hooks/security-scan.json`

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "type": "command",
        "command": "bandit -r src/ -f json -o bandit-report.json && echo '{\"continue\": true, \"systemMessage\": \"Security scan passed\"}' || echo '{\"continue\": false, \"stopReason\": \"Security issues detected\", \"systemMessage\": \"Check bandit-report.json\"}'",
        "timeout": 60
      }
    ]
  }
}
```

**Behavior**: Runs Bandit security scan after edits, blocks if issues found.

### Example 3: Terraform Validation (PostToolUse)

**File**: `.github/hooks/tf-validate.json`

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "type": "command",
        "command": "terraform fmt -check && terraform validate",
        "windows": "powershell -Command \"terraform fmt -check; terraform validate\"",
        "cwd": "infrastructure",
        "timeout": 45
      }
    ]
  }
}
```

**Behavior**: Validates Terraform syntax and formatting after IaC changes.

### Example 4: Approval Workflow (PreToolUse)

**File**: `.github/hooks/require-approval.json`

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "type": "command",
        "command": "./scripts/approval-gate.sh",
        "timeout": 30
      }
    ]
  }
}
```

**scripts/approval-gate.sh**:
```bash
#!/bin/bash
read -r input
tool_name=$(echo "$input" | jq -r '.tool_name')

if [[ "$tool_name" == "run_in_terminal" ]]; then
  echo '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"ask","permissionDecisionReason":"Terminal commands require approval"}}'
  exit 0
fi

echo '{"continue":true}'
exit 0
```

**Behavior**: Requires user approval before running terminal commands.

### Example 5: Audit Logging (PreToolUse)

**File**: `.github/hooks/audit-log.json`

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "type": "command",
        "command": "./scripts/log-tool-use.sh",
        "timeout": 5
      }
    ]
  }
}
```

**scripts/log-tool-use.sh**:
```bash
#!/bin/bash
read -r input
echo "$input" >> .copilot-audit.log
echo '{"continue":true}'
exit 0
```

**Behavior**: Logs all tool invocations to audit file.

---

## 🔐 Security Considerations

### Best Practices

- ✅ **Review all commands**: Understand what each hook does
- ✅ **Use absolute paths**: Avoid PATH hijacking
- ✅ **Validate input**: Sanitize all data from stdin
- ✅ **Timeout appropriately**: Prevent infinite hangsTimeout: 30s max
- ✅ **Test thoroughly**: Run hooks manually before committing
- ✅ **Protect hook files**: Use `chat.tools.edits.autoApprove` to prevent edits
- ✅ **Least privilege**: Only run necessary commands

### Common Vulnerabilities

| Risk | Example | Mitigation |
|------|---------|------------|
| **Command injection** | Unsanitized user input in command | Validate and escape input |
| **Path traversal** | `../../etc/passwd` | Use absolute paths |
| **Credential exposure** | API keys in scripts | Use environment variables |
| **Infinite loops** | Hook calls itself | Check `stop_hook_active` flag |
| **Resource exhaustion** | No timeout | Set reasonable timeout |

### Prevent Hook Edits

```json
{
  "chat.tools.edits.autoApprove": {
    ".github/hooks/**": "never"
  }
}
```

---

## 🔗 SEE ALSO

**Documentation**:
- [Hook Deep Dive](../advanced/hooks-advanced.md) - Advanced patterns and protocol details
- [Choosing the Right Tool](../getting-started/decision-tree.md)
- [Skills Documentation](03-skills.md) - For complex workflows

**Templates**:
- [Hook Examples](../../templates/hooks/) - Ready-to-use hooks
- [Python Formatting Hook](../../templates/hooks/format-python.json)
- [Security Scan Hook](../../templates/hooks/security-scan.json)
- [Terraform Validation Hook](../../templates/hooks/tf-validate.json)

**Examples**:
- [AI Agent Project Example](../../examples/ai-agent-project/)
- [Cloud/DevOps Project Example](../../examples/cloud-devops-project/)

**Reference**:
- [Quick Reference](../reference/quick-reference.md) - Syntax cheat sheet
- [Best Practices](../reference/best-practices.md) - Recommended patterns
- [Troubleshooting](../reference/troubleshooting.md) - Common issues
