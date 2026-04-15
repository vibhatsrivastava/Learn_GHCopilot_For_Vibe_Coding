# Joining an Existing Project - GitHub Copilot Customizations

> **TL;DR**: Discover existing customizations in 3 steps: Find files → Understand conventions → Contribute improvements. Use Diagnostics view to see what's loaded.

[Home](../../README.md) > [Scenarios](README.md) > Joining Existing Projects

---

## 🎯 Overview

When joining an existing codebase, Copilot customizations encode team knowledge, conventions, and workflows. This guide helps you **discover, understand, and contribute** to existing customizations quickly.

**Time to Productivity**: 1-2 days

---

## 📋 3-Step Discovery Process

### Step 1: **DISCOVER** - Find Existing Customizations

### Step 2: **UNDERSTAND** - Learn Team Conventions

### Step 3: **CONTRIBUTE** - Add or Improve Customizations

---

## 🔍 Step 1: DISCOVER (30 minutes)

### Quick File Search

Check these locations in order:

```bash
# 1. Always-on Instructions (highest priority)
.github/copilot-instructions.md
AGENTS.md
.claude/CLAUDE.md

# 2. File-based Instructions
.github/instructions/
.claude/rules/

# 3. Prompts
.github/prompts/

# 4. Skills
.github/skills/

# 5. Agents
.github/agents/
.claude/agents/

# 6. Hooks
.github/hooks/
.claude/settings.json
```

### Use VS Code Search

```bash
# In VS Code terminal or Command Palette search:
# Search for instruction files
fd -e .instructions.md

# Search for prompt files
fd -e .prompt.md

# Search for agent files
fd -e .agent.md

# Search for skills
fd SKILL.md
```

### Run Diagnostics (Best Method)

```
1. Open Chat (Ctrl+I / Cmd+I)
2. Right-click anywhere in Chat view
3. Select "Diagnostics"
4. View loaded customization files and errors
```

**Diagnostics shows**:
- All loaded instruction files
- Available prompts and skills
- Custom agents
- Active hooks
- Load errors (if any)

### Check Available Commands

```bash
# In Chat, type:
/

# This shows:
# - Available prompts (/prompt-name)
# - Skills (/skill-name)
# - Built-in commands (/init, /create-prompt, etc.)
```

### Check Available Agents

```
1. Click agent dropdown in Chat input
2. See custom agents (e.g., @planner, @security-reviewer)
3. Default agents also listed (@workspace, @vscode, etc.)
```

**✅ Discovery Checklist**:
- [ ] Searched for customization files
- [ ] Ran Diagnostics view
- [ ] Listed available `/` commands
- [ ] Checked agent dropdown
- [ ] Noted found customizations

---

## 📚 Step 2: UNDERSTAND (1-2 hours)

### Read Instructions First

**Start with always-on instructions**:
```bash
# Read these files carefully:
cat .github/copilot-instructions.md
cat AGENTS.md  # if exists
```

**Key information to extract**:
- ✅ Tech stack and architecture decisions
- ✅ Coding standards and conventions
- ✅ Team-specific patterns
- ✅ File organization principles
- ✅ Testing requirements

### Explore File-Based Instructions

```bash
# Check scoped instructions:
ls .github/instructions/

#Example output:
# python-backend.instructions.md
# terraform-infra.instructions.md
# api-design.instructions.md
```

**Read each file** to understand domain-specific rules:
```bash
cat .github/instructions/python-backend.instructions.md
```

**Note the` applyTo` patterns**:
```yaml
---
applyTo: 'src/backend/**/*.py'
---
```

### Test Available Prompts

```bash
# In Chat, try each prompt:
/scaffold-component MyComponent
/generate-tests src/app.py
/deploy-staging
```

**Observe**:
- What inputs are required?
- What does the output look like?
- When would you use each prompt

### Examine Skills

```bash
# Read skill descriptions: find .github/skills -name "SKILL.md" -exec head -20 {} \;

# Try invoking a skill:
/api-integration-test
```

**Understand**:
- Multi-step workflows available
- When to use each skill
- What resources they include

### Try Custom Agents

```bash
# Select an agent from dropdown (e.g., @planner)
# Ask a question:
"How should I implement the user authentication feature?"

# Compare with default agent behavior
```

**Understand**:
- What tools each agent has/lacks
- Specialized behavior per agent
- When to switch agents

### Review Hooks (If Any)

```bash
# Check hooks configuration:
cat .github/hooks/*.json

# Example:
cat .github/hooks/format-python.json
```

**Understand**:
- What automation runs automatically
- When hooks trigger (PreToolUse, PostToolUse, etc.)
- Security or quality policies enforced

**✅ Understanding Checklist**:
- [ ] Read all instruction files
- [ ] Tested available prompts
- [ ] Explored skills
- [ ] Tried custom agents
- [ ] Reviewed hooks configuration
- [ ] Noted key conventions

---

## 🤝 Step 3: CONTRIBUTE (Ongoing)

### Start with User-Level Customizations

**Personal preferences** (don't affect team):
```bash
# Create user-level files:
~/.copilot/instructions/
~/.copilot/prompts/
~/.copilot/agents/
```

**Example**: Personal shortcuts or coding preferences

### Propose Team-Level Improvements

**Good candidates for contribution**:
- Instructions for new technologies/frameworks
- Prompts for tasks you repeat often
- Skills for common debug workflows
- Agents for new roles (e.g., API tester)
- Hooks for quality improvements

### Contribution Process

```bash
# 1. Create feature branch
git checkout -b feature/add-pytest-instructions

# 2. Add/modify customization file
# Example: .github/instructions/pytest-standards.instructions.md

# 3. Test thoroughly
# - Use Diagnostics to verify loading
# - Test with actual Copilot interactions

# 4. Commit and push
git add .github/instructions/pytest-standards.instructions.md
git commit -m "Add pytest testing standards instructions"
git push origin feature/add-pytest-instructions

# 5. Create pull request
# Explain what the customization does and why it's useful
```

### Testing Changes Locally

```
# Before committing:
1. Save customization file
2. Open Diagnostics (right-click Chat)
3. Verify file is loaded
4. Test in Chat with relevant requests
5. Refine based on results
```

### Team Discussion

**When proposing changes**:
- Explain the problem solved
- Show before/after examples
- Consider team preferences
- Be open to feedback

**✅ Contribution Checklist**:
- [ ] Tested changes locally
- [ ] Verified with Diagnostics
- [ ] Created feature branch
- [ ] Wrote clear commit message
- [ ] Created PR with explanation

---

## 💼 Example: Joining Cloud/DevOps Project

### Discovery Phase

**Found files**:
```
.github/
├── copilot-instructions.md (Terraform + AWS conventions)
├── prompts/
│   ├── create-terraform-module.prompt.md
│   └── deploy-infrastructure.prompt.md
├── skills/
│   └── cloud-deployment/SKILL.md
├── agents/
│   ├── security-reviewer.agent.md
│   └── devops-specialist.agent.md
└── hooks/
    ├── tf-validate.json
    └── tfsec-scan.json
```

**Diagnostics output**:
- Instructions: 1 loaded (copilot-instructions.md)
- Prompts: 2 available
- Skills: 1 available (cloud-deployment)
- Agents: 2 custom agents
- Hooks: 2 active (PreToolUse, PostToolUse)

### Understanding Phase

**Key findings**:
- **Standards**: Terraform modules follow specific naming (env-resource-purpose)
- **Architecture**: Multi-account AWS setup with separate dev/staging/prod
- **Workflow**: `/create-terraform-module` → manual review → `/deploy-infrastructure`
- **Agents**: `@security-reviewer` blocks unsafe IaC patterns, `@devops-specialist` for infrastructure work
- **Automation**: Hooks run `terraform validate` and `tfsec` after every edit

### Contribution Phase

**Added value**:
- Created `docker-standards.instructions.md` (team adopting containers)
- Added `/generate-dockerfile` prompt for service containerization
- Proposed `container-security` skill for image scanning workflow

See [complete example](../../examples/cloud-devops-project/) for full implementation.

---

## 🚨 Troubleshooting Discovery Issues

### "I don't see any customization files"

**Possible reasons**:
- Customizations not set up yet (suggest starting with `/init`)
- Files in non-standard locations (check VS Code settings)
- Monorepo setup (enable `chat.useCustomizationsInParentRepositories`)

### "Diagnostics shows errors loading files"

**Common issues**:
- Invalid YAML frontmatter syntax
- Wrong file locations
- Missing required fields (`name` in skills)

**Fix**: Check error messages in Diagnostics, fix syntax errors

### "Prompts/skills don't appear in `/` menu"

**Possible reasons**:
- `user-invocable: false` in frontmatter
- Files not in configured locations
- Syntax errors preventing loading

**Fix**: Run Diagnostics to see load errors

### "Custom agents not showing in dropdown"

**Possible reasons**:
- `user-invocable: false` in agent frontmatter
- `disable-model-invocation: true` (hidden from UI)
- Syntax errors in `.agent.md` file

**Fix**: Validate agent file YAML and check Diagnostics

---

## 📊 Quick Discovery Commands

| What to Find | Command |
|--------------|---------|
| All customization files | `fd -e .md -e .json \| grep -E '(instructions\|prompt\|SKILL\|agent\|hooks)'` |
| Always-on instructions | `cat .github/copilot-instructions.md` |
| Available prompts | Type `/` in Chat |
| Custom agents | Check agent dropdown in Chat |
| Active hooks | `cat .github/hooks/*.json` |
| Load errors | Right-click Chat → Diagnostics |

---

## 🔗 See Also

- [Starting from Scratch](starting-from-scratch.md) - If customizations don't exist yet
- [Feature Documentation](../features/) - Deep dives on each type
- [Troubleshooting Guide](../reference/troubleshooting.md) - Common issues
- [Example: Cloud/DevOps Project](../../examples/cloud-devops-project/) - Complete setup

**Next**: Deep dive into [Feature Documentation](../features/) →
