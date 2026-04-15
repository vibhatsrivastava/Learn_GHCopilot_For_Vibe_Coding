# What are GitHub Copilot Customizations?

> **TL;DR**: Copilot customizations are configuration files that tailor AI behavior for your project. Choose Instructions for standards, Prompts for tasks, Skills for workflows, Agents for personas, and Hooks for automation.

[Home](../../README.md) > [Getting Started](README.md) > What are Customizations?

---

## 🎯 Overview

GitHub Copilot customizations are **Markdown and JSON  files** that define how Copilot behaves in your project. They allow you to:
- Encode coding standards and conventions
- Create reusable task commands
- Build multi-step automated workflows
- Define specialized AI personas
- Automate quality gates and security checks

---

## 📦 The Five Customization Types

### 1. **Instructions** (`.instructions.md`)
**What**: Markdown files defining coding standards and project context.

**File Type**: `.github/copilot-instructions.md` (always-on) or `*.instructions.md` (conditional)

**When to Use**:
- ✅ Project-wide conventions (naming, architecture decisions)
- ✅ Language-specific coding standards
- ✅ Framework patterns and best practices
- ✅ Technology stack declarations

**Example**: Python typing standards, React component patterns, API design guidelines

---

### 2. **Prompts** (`.prompt.md`)
**What**: Reusable slash commands that execute specific tasks in chat.

**File Type**: `.github/prompts/*.prompt.md`

**When to Use**:
- ✅ Repeatable scaffolding tasks (generate component, create API endpoint)
- ✅ Code generation patterns
- ✅ PR descriptions or documentation generation
- ✅ Single-purpose automation

**Example**: `/scaffold-fastapi-endpoint`, `/generate-tests`, `/create-pr-description`

---

### 3. **Skills** (`SKILL.md`)
**What**: Portable folders with instructions, scripts, and resources for complex workflows.

**File Type**: `.github/skills/*/SKILL.md` (directory structure)

**When to Use**:
- ✅ Multi-step specialized workflows
- ✅ Tasks requiring scripts or external resources
- ✅ Team-shared domain knowledge
- ✅ Portable capabilities across projects

**Example**: API integration testing, deployment automation, debugging workflows

---

### 4. **Agents** (`.agent.md`)
**What**: Specialized AI personas with specific tools, instructions, and behaviors.

**File Type**: `.github/agents/*.agent.md`

**When to Use**:
- ✅ Role-based workflows (planner, reviewer, implementer)
- ✅ Tool restrictions (read-only planning, security-focused review)
- ✅ Guided multi-agent handoffs
- ✅ Model preferences per role

**Example**: Security reviewer, planner, DevOps specialist, test writer

---

### 5. **Hooks** (`hooks/*.json`)
**What**: Shell commands executed at AI lifecycle events for deterministic automation.

**File Type**: `.github/hooks/*.json`

**When to Use**:
- ✅ Code quality enforcement (auto-formatting after edits)
- ✅ Security policies (block dangerous operations)
- ✅ Audit trails (log all tool invocations)
- ✅ Pre/post-operation validation

**Example**: Auto-format with Black, security scanning, Terraform validation

---

## 📊 Comparison Table

| Feature | File Location | Complexity | Best For | Auto-Applied |
|---------|--------------|------------|----------|--------------|
| **Instructions** | `.github/copilot-instructions.md` | ⭐ Easy | Standards, context | ✅ Yes |
| **Prompts** | `.github/prompts/*.prompt.md` | ⭐⭐ Easy | Task commands | ❌ Manual (`/command`) |
| **Skills** | `.github/skills/*/SKILL.md` | ⭐⭐⭐ Moderate | Multi-step workflows | ✅ Auto or `/command` |
| **Agents** | `.github/agents/*.agent.md` | ⭐⭐⭐ Moderate | Specialized personas | ❌ Manual (select agent) |
| **Hooks** | `.github/hooks/*.json` | ⭐⭐⭐⭐ Advanced | Lifecycle automation | ✅ Yes (event-based) |

---

## 🔄 How They Work Together

Customizations complement each other in a typical workflow:

```
1. Instructions → Set project standards (always active)
2. Prompts → Quick task automation (/scaffold-api)
3. Skills → Complex workflows when needed (auto-invoked or /api-test)
4. Agents → Switch personas for different phases (Planner → Implementer)
5. Hooks → Automatic quality/security checks (format code after edits)
```

---

## 🎓 Learning Order

**Recommended progression**:
1. **Start**: Instructions (easiest, biggest impact)
2. **Then**: Prompts (reusable commands)
3. **Next**: Skills (when you need multi-step workflows)
4. **Advanced**: Agents (when you need role separation)
5. **Expert**: Hooks (automation and governance)

---

## 🔗 See Also

- [Choosing the Right Tool](decision-tree.md) - Decision guide for selecting customization types
- [Feature Documentation](../features/) - Detailed docs for each type
- [Quick Reference](../reference/quick-reference.md) - Syntax cheat sheet

**Next**: [Prerequisites](prerequisites.md) →
