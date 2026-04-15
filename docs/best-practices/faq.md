# Frequently Asked Questions

Quick answers to common questions about GitHub Copilot customizations.

> [← Back to Best Practices](README.md)

---

## General

### What are GitHub Copilot customizations?
Configuration files that teach Copilot about your team's coding standards, patterns, and workflows. Includes Instructions, Prompts, Skills, Agents, and Hooks.

### Do I need Copilot Business/Enterprise?
- **Instructions/Prompts**: Available to all Copilot users
- **Skills/Agents/Hooks**: Require Copilot Business or Enterprise

### Where should I put customization files?
- **Workspace**: `.github/copilot/` (recommended for teams)
- **User**: `~/.copilot/` (personal preferences)
- **Organization**: Centralized repository (large teams)

### Can I use multiple customizations together?
Yes! Customizations are merged based on priority and scope. Higher priority wins on conflicts.

---

## Instructions

### How many instructions should I have?
Start with 3-5 focused instructions. Add more as needed, but keep each under 200 lines.

### What if my instructions conflict?
Use the `priority` field (higher number = higher priority):
- 2000+: Mandatory org policies
- 1000: Org-wide standards
- 900: Team-specific
- 500: Project-specific
- 100: Personal preferences

### Can I use instructions for multiple languages?
Yes, use separate files with `applyTo` patterns:
```markdown
python.instructions.md → applyTo: ["**/*.py"]
typescript.instructions.md → applyTo: ["**/*.ts"]
```

### How specific should instructions be?
Very specific! 
- ❌ "Write clean code"
- ✅ "Use FastAPI with Pydantic for validation. Include type hints and docstrings."

---

## Prompts

### What's the difference between Prompts and Instructions?
- **Instructions**: Teach Copilot principles (how to write code)
- **Prompts**: Generate code from templates (scaffolding)

### How do I create reusable prompts?
Use input variables with defaults:
```markdown
${input:modelName:User}
${input:tableName:users}
${input:includeTimestamps:true}
```

### Can prompts call other prompts?
Not directly. Create a Skill that invokes multiple prompts in sequence.

### How do I test prompts?
Invoke manually in Copilot chat: `/scaffold-api UserAPI`

---

## Skills

### What makes a good skill?
Multi-step workflows that combine:
- File reading/searching
- Data processing/analysis
- Code generation
- Validation/testing

### Can skills access external APIs?
With MCP servers, yes! Connect to databases, APIs, cloud services.

### How long should a skill take?
Aim for < 30 seconds. Break longer workflows into multiple skills.

### Can skills modify files?
Skills can generate code, but user must accept changes (except with hooks).

---

## Agents

### When should I create an agent vs instruction?
- **Agent**: Specialized expert for complex tasks (security reviews, planning)
- **Instruction**: General coding principles applied everywhere

### Why use low temperature for agents?
Agents need consistent, predictable behavior (0.2-0.4). High temperature creates randomness.

### Can I have multiple agents?
Yes! Each agent specializes in different domains. Copilot invokes appropriate agent based on context.

### How do I test agents?
Use `@agentName` in Copilot chat: `@security-reviewer check this code`

---

## Hooks

### What's the difference between hooks and Skills?
- **Skills**: Interactive, user-invoked workflows
- **Hooks**: Automated, triggered by events (save, commit, accept changes)

### Do hooks block my workflow?
Only critical failures abort. Most hooks run async with notifications.

### Can hooks modify my code?
Yes! Pre-accept hooks can format, lint, or validate before changes apply.

### How do I disable a hook temporarily?
Comment out in config, or set `"enabled": false`

---

## MCP Servers

### What can MCP servers do?
- Query databases
- Search filesystems
- Call APIs
- Access cloud services
- Run custom tools

### Are MCP servers secure?
Use read-only mode when possible, validate inputs, audit access. Never hardcode credentials.

### Can I create custom MCP servers?
Yes! Use Python or JavaScript MCP SDK to build custom integrations.

### Do servers run locally or remotely?
Both! Servers can run locally (filesystem, local DB) or connect to remote services (cloud APIs).

---

## Organization Setup

### How do I deploy customizations to my team?
1. Create centralized repository (`org/copilot-config`)
2. Use sync scripts to copy to team repos
3. Enforce through compliance hooks

### Can team members override org settings?
- **Mandatory** settings (priority 2000+): Cannot override
- **Standard** settings (1000): Can override locally
- **Recommendations** (< 1000): Fully overrideable

### How do I track adoption?
Analytics script (see [org-level-setup.md](../advanced/org-level-setup.md))

### What if someone doesn't want customizations?
- Disable in personal settings
- Remove `.github/copilot` from repository
- Keep user-level folder empty

---

## Performance

### Why is Copilot slow with my customizations?
Common causes:
- Instructions too large (> 200 lines each)
- Too many instruction files (> 10-15)
- Slow hooks (> 5 seconds)
- MCP server latency

### How do I optimize performance?
- Keep instructions focused and concise
- Cache hook results
- Use appropriate timeouts  
- Enable parallel execution where possible

###Do customizations increase token usage?
Yes, slightly. Instructions add to context window. Keep total under 2000 tokens.

---

## Testing

### How do I test customizations before deploying?
1. Start in personal `~/.copilot/` folder
2. Test with real code
3. Move to project `.github/copilot/`
4. Pilot with small team
5. Deploy org-wide

### Can I test hooks without triggering them?
Yes! Use dry-run mode:
```bash
copilot-hook test format-python --dry-run --file test.py
```

### How do I validate YAML frontmatter?
```bash
python3 -c "import yaml; yaml.safe_load(open('file.md').read().split('---')[1])"
```

---

## Version Control

### Should I commit customizations to Git?
**Yes!** Treat as code: commit, review, version.

### What should be in .gitignore?
- Cache files (`.cache/`, `*.log`)
- Temporary files
- User-specific overrides (`.copilot-local.json`)

### How do I handle breaking changes?
1. Announce deprecation (30 days notice)
2. Provide migration guide
3. Update major version number
4. Remove after transition period

---

## Troubleshooting

### Customizations not loading?
1. Check file location (`.github/copilot/`)
2. Validate YAML frontmatter
3. Reload VS Code window
4. Check applyTo patterns match files

### Instructions being ignored?
1. Be more specific
2. Check priority conflicts
3. Verify file matches applyTo pattern
4. Reduce instruction size

### Hooks not triggering?
1. Check trigger event spelling
2. Verify file patterns
3. Test command availability (`which black`)
4. Review conditions

See [Troubleshooting Guide](troubleshooting.md) for details.

---

## Advanced Topics

### Can I use customizations with Claude/other models?
Instructions work with Claude Code files (`.claude/` directory). Agents/hooks are Copilot-specific.

### Can I integrate with CI/CD?
Yes! Hooks can trigger on commit. Skills can be invoked in CI pipelines.

### Can customizations call external services?
Yes, via MCP servers or custom hook scripts.

### Can I monetize customizations?
Check GitHub's terms. Generally OK for internal tools, consult legal for commercial offerings.

---

## Best Practices

### What's the #1 tip for success?
**Start simple.** Begin with 1-2 basic instructions. Add complexity incrementally based on team feedback.

### How often should I update customizations?
- **Monthly**: Review metrics, minor updates
- **Quarterly**: Major refactoring
- **As needed**: Bug fixes, new features

### Should I use all customization types?
No! Use what you need:
- **Everyone**: Start with Instructions
- **Scaffolding**: Add Prompts
- **Workflows**: Add Skills
- **Automation**: Add Hooks
- **Specialists**: Add Agents

---

## Getting Help

### Where can I learn more?
- This documentation repository
- [GitHub Copilot Docs](https://docs.github.com/copilot)
- [Microsoft Copilot Documentation](https://learn.microsoft.com/copilot)

### How do I report bugs?
File issue on GitHub with:
- VS Code & Copilot versions
- Customization file causing issue
- Debug logs
- Steps to reproduce

### Can I contribute to this documentation?
Yes! See [CONTRIBUTING.md](../../CONTRIBUTING.md)

---

**← Previous:** [Troubleshooting](troubleshooting.md)  
**→ Next:** [Example Projects](../../examples/README.md)
