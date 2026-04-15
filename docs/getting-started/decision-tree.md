# Choosing the Right Customization Tool

> **TL;DR**: Use this decision guide to select the right customization type for your needs. Instructions for standards, Prompts for tasks, Skills for workflows, Agents for roles, Hooks for automation.

[Home](../../README.md) > [Getting Started](README.md) > Choosing the Right Tool

---

## 🎯 Quick Decision Tree

```mermaid
graph TD
    A[What do you need?] --> B{Encoding standards/<br/>conventions?}
    B -->|Yes| C[Instructions]
    B -->|No| D{Repeatable<br/>task?}
    D -->|Yes| E{Single step<br/>or multi-step?}
    E -->|Single step| F[Prompt]
    E -->|Multi-step| G[Skill]
    D -->|No| H{Need different<br/>AI personas?}
    H -->|Yes| I[Agent]
    H -->|No| J{Automate<br/>lifecycle events?}
    J -->|Yes| K[Hook]
    J -->|No| L[Start with Instructions]
```

---

## 📋 Decision Matrix

### **Scenario → Recommended Tool**

| Your Need | Use This | Why |
|-----------|----------|-----|
| Define Python coding standards | **Instructions** | Always-on context for consistency |
| Generate FastAPI endpoint on demand | **Prompt** | Reusable slash command for quick scaffolding |
| Run multi-step API integration tests | **Skill** | Complex workflow with scripts and validation |
| Separate planning from implementation | **Agent** | Different tools/behaviors per role |
| Auto-format code after every edit | **Hook** | Deterministic automation at lifecycle events |
| Document team architecture decisions | **Instructions** | Shared context for all developers |
| Create Terraform module template | **Prompt** | One-off generation task |
| Deploy application (build → test → deploy) | **Skill** | Multi-step with external scripts |
| Security-focused code review | **Agent** | Read-only persona with security focus |
| Block commits without tests | **Hook** | Pre-commit validation |

---

## 🔍 Detailed Decision Criteria

### Choose **Instructions** when:
- ✅ You need coding conventions applied automatically
- ✅ Context should be included in every chat request
- ✅ Standards apply project-wide or to specific file patterns
- ✅ You're encoding team knowledge and best practices
- ❌ NOT for task execution or automation

**Example**: "Always use type hints in Python" or "Follow DDD architecture patterns"

---

### Choose **Prompts** when:
- ✅ You have a repeatable single-purpose task
- ✅ You want a slash command (e.g., `/scaffold-component`)
- ✅ Task can be completed in one interaction
- ✅ You need variable placeholders for user input
- ❌ NOT for multi-step workflows or stateful processes

**Example**: `/generate-api-endpoint` to scaffold REST endpoint with boilerplate

---

### Choose **Skills** when:
- ✅ Workflow requires multiple steps or external resources
- ✅ You need to include scripts, templates, or examples
- ✅ Knowledge should be portable across projects
- ✅ Task may involve running commands or validation
- ❌ NOT for simple one-liners or pure code generation

**Example**: API testing workflow that validates, tests, and reports results

---

### Choose **Agents** when:
- ✅ You need different AI behaviors for different roles
- ✅ Tool restrictions are required (e.g., read-only planning)
- ✅ You want guided handoffs between phases (plan → implement → review)
- ✅ Specific models work better for specific tasks
- ❌ NOT if you just need a one-time command or standard automation

**Example**: Planner agent (no write tools) → Implementer agent (full access) → Reviewer agent (security focus)

---

### Choose **Hooks** when:
- ✅ You need deterministic automation at lifecycle points
- ✅ Enforcement of quality or security policies is required
- ✅ You want to run external tools automatically
- ✅ Audit trails or logging are needed
- ❌ NOT for AI-driven workflows or complex decision-making

**Example**: Run Bandit security scan after any file edit, auto-format with Black/isort

---

## 🎓 Common Combinations

Real projects often combine multiple types:

### **Scenario 1: New Python AI Agent Project**
```
Instructions → Python + AI standards (always active)
Prompt → /scaffold-agent for boilerplate
Skill → /debug-agent for troubleshooting workflow
Agent → Tester agent (focused on test generation)
Hook → Black formatting + Bandit security scan
```

### **Scenario 2: Cloud/DevOps Infrastructure**
```
Instructions → Terraform + AWS conventions
Prompt → /create-terraform-module
Skill → /deploy-infrastructure (multi-step deployment)
Agent → Security reviewer (check IaC compliance)
Hook → terraform validate + tfsec scan
```

---

## ⚠️ Common Mistakes

| Mistake | Problem | Solution |
|---------|---------|----------|
| Using Prompt for multi-step | Prompts are single-purpose | Use Skill instead |
| Using Agent for simple task | Overhead and complexity | Use Prompt instead |
| Using Hook for AI logic | Hooks run shell commands | Use Skill or Agent |
| Too many Instructions | Context overload | Keep concise, use file-based patterns |
| Ignoring Instructions | Missing easy wins | Start with Instructions first |

---

## 🚀 Recommended Starting Point

**For everyone**:
1. **Start with Instructions** - Biggest impact, lowest complexity
2. **Add Prompts** - For tasks you repeat often
3. **Grow into Skills** - When you hit multi-step needs
4. **Consider Agents** - When you want role separation
5. **Add Hooks** - When you need governance/automation

---

## 📊 Quick Reference Table

| Feature | Activation | File Location | Complexity | Use Case |
|---------|-----------|---------------|------------|----------|
| Instructions | Automatic | `.github/copilot-instructions.md` | ⭐ | Standards |
| Prompts | `/command` | `.github/prompts/*.prompt.md` | ⭐⭐ | Tasks |
| Skills | Auto or `/command` | `.github/skills/*/SKILL.md` | ⭐⭐⭐ | Workflows |
| Agents | Select agent | `.github/agents/*.agent.md` | ⭐⭐⭐ | Personas |
| Hooks | Event-based | `.github/hooks/*.json` | ⭐⭐⭐⭐ | Automation |

---

## 🔗 See Also

- [Instructions Documentation](../features/01-instructions.md) - Deep dive on Instructions
- [Prompts Documentation](../features/02-prompts.md) - Deep dive on Prompts  
- [Skills Documentation](../features/03-skills.md) - Deep dive on Skills
- [Agents Documentation](../features/04-agents.md) - Deep dive on Agents
- [Hooks Documentation](../features/05-hooks.md) - Deep dive on Hooks

**Next**: [Starting from Scratch](../scenarios/starting-from-scratch.md) or [Joining Existing Projects](../scenarios/joining-existing-project.md) →
