# Best Practices

Essential patterns and principles for effective GitHub Copilot customizations.

> [← Back to Home](../../README.md)

---

## Core Principles

### 1. Start Simple, Iterate
Begin with basic Instructions, add complexity as needed. Don't over-engineer initially.

### 2. Document Everything
Every customization should have clear purpose, usage examples, and when to apply it.

### 3. Test Thoroughly
Validate customizations with real code before team-wide deployment.

### 4. Monitor Effectiveness
Track metrics: code quality, review time, bug rates. Adjust based on data.

### 5. Version Control
Treat customizations as code: commit, review, roll back when needed.

## Instructions

✓ **Be Specific**: "Use FastAPI with Pydantic models" vs "Use good API design"  
✓ **Include Examples**: Show concrete code patterns  
✓ **Set Priority**: Use priority field (1000 = org, 900 = team, 500 = project)  
✓ **Apply Selectively**: Use `applyTo` patterns to target specific files  
✓ **Keep Focused**: One concern per instruction file

✗ **Don't Be Vague**: Avoid "write good code"  
✗ **Don't Overload**: Keep under 200 lines  
✗ **Don't Duplicate**: Share common instructions via includes  
✗ **Don't Forget YAML**: Always include valid frontmatter

## Prompts

✓ **Clear Variables**: `${input:apiName:UserAPI}` with defaults  
✓ **Complete Templates**: Include all necessary boilerplate  
✓ **Error Handling**: Show how to handle edge cases  
✓ **Realistic Examples**: Use production-like scenarios  
✓ **One Purpose**: Each prompt does one thing well

✗ **Don't Over-Parameterize**: Too many variables = confusing  
✗ **Don't Skip Validation**: Include input validation in templates  
✗ **Don't Assume Context**: Explicit is better than implicit

## Skills

✓ **Multi-Step Workflows**: Break complex tasks into steps  
✓ **Tool Integration**: Use appropriate tools for each step  
✓ **Error Recovery**: Handle failures gracefully  
✓ **Clear Output**: Provide actionable results  
✓ **Idempotent**: Safe to run multiple times

✗ **Don't Make Fragile**: Handle missing files, network issues  
✗ **Don't Skip Cleanup**: Always clean up temporary resources  
✗ **Don't Ignore Errors**: Fail fast with clear messages

## Agents

✓ **Clear Expertise**: Define specific domain clearly  
✓ **Appropriate Tools**: Limit to relevant tools only  
✓ **Low Temperature**: 0.2-0.4 for consistent behavior  
✓ **Scoped Apply**: Target specific file patterns  
✓ **Documented Patterns**: Include examples in agent definition

✗ **Don't Over-Scope**: Avoid "do everything" agents  
✗ **Don't High Temperature**: Agents need consistency, not creativity  
✗ **Don't Skip Context**: Provide sufficient background in system prompt

## Hooks

✓ **Fast Execution**: < 2 seconds for most hooks  
✓ **Clear Feedback**: Notify users of what's happening  
✓ **Graceful Degradation**: Continue on non-critical failures  
✓ **Caching**: Cache expensive operations  
✓ **Appropriate Triggers**: Match event to action

✗ **Don't Block Unnecessarily**: Only abort on critical failures  
✗ **Don't Long Timeouts**: Set reasonable limits  
✗ **Don't Silent Failures**: Always log errors  
✗ **Don't Ignore Performance**: Monitor execution time

## File Organization

### Workspace Structure
```
.github/
└── copilot/
    ├── instructions/
    │   ├── 01-coding-standards.instructions.md
    │   ├── 02-testing.instructions.md
    │   └── 03-security.instructions.md
    ├── prompts/
    │   ├── api-endpoint.prompt.md
    │   └── test-suite.prompt.md
    ├── skills/
    │   └── api-testing/
    │       ├── SKILL.md
    │       └── helpers.py
    ├── agents/
    │   ├── reviewer.agent.md
    │   └── planner.agent.md
    └── hooks/
        ├── format.json
        └── validate.json
```

### Naming Conventions
- Instructions: `{priority}-{concern}.instructions.md` (e.g., `01-python-style.instructions.md`)
- Prompts: `{action}-{target}.prompt.md` (e.g., `scaffold-api.prompt.md`)
- Skills: `{action}/SKILL.md` (e.g., `deployment/SKILL.md`)
- Agents: `{role}.agent.md` (e.g., `security-reviewer.agent.md`)
- Hooks: `{action}.json` (e.g., `pre-commit-format.json`)

## Team Collaboration

### Pull Request Templates
Always review customization changes:
```markdown
## Customization Changes

**Type**: [ ] Instruction [ ] Prompt [ ] Skill [ ] Agent [ ] Hook

**Scope**: [ ] Org-wide [ ] Team [ ] Project

**Impact**: Describe who this affects and how

**Testing**: How was this customization tested?

**Examples**: Show before/after or usage examples
```

### Change Management
1. **Propose**: Create PR with customization
2. **Review**: Team reviews impact and correctness
3. **Test**: Pilot with subset of team
4. **Deploy**: Merge and monitor
5. **Iterate**: Gather feedback and improve

## Security

### Secrets Management
✓ **Use Environment Variables**: `${env:API_KEY}`  
✓ **Use Secret Managers**: AWS Secrets Manager, Azure KeyVault  
✓ **Rotate Regularly**: Automated rotation for credentials  
✓ **Audit Access**: Log who accesses what secrets

✗ **Never Hardcode**: No credentials in customization files  
✗ **Don't Commit Secrets**: Use .gitignore for sensitive files  
✗ **Don't Share Broadly**: Limit access to sensitive customizations

### Code Validation
- **Always scan for vulnerabilities**: Use Bandit, Snyk hooks
- **Enforce authentication**: Require auth in compliance instructions
- **Validate inputs**: Include validation in prompts and skills
- **Audit trails**: Log security-relevant operations

## Performance

### Optimization Checklist
- [ ] Instructions: Keep under 200 lines each
- [ ] Prompts: Use template placeholders efficiently
- [ ] Skills: Cache repeated operations
- [ ] Agents: Use appropriate temperature and token limits
- [ ] Hooks: Set timeouts, use parallel execution

### Monitoring
```python
# Track hook performance
{
  "name": "monitored-hook",
  "actions": [{
    "type": "command",
    "command": "validator",
    "monitoring": {
      "trackDuration": true,
      "alertThreshold": 5000,
      "logDetail": "summary"
    }
  }]
}
```

## Common Patterns

### Multi-Language Projects
```
.github/copilot/
├── instructions/
│   ├── python.instructions.md      # applyTo: "**/*.py"
│   ├── typescript.instructions.md  # applyTo: "**/*.ts"
│   └── terraform.instructions.md   # applyTo: "**/*.tf"
```

### Microservices Architecture
```
services/
├── api/
│   └── .github/copilot/           # API-specific customizations
├── worker/
│   └── .github/copilot/           # Worker-specific customizations
└── shared/
    └── .github/copilot/           # Shared across services (symlink)
```

### Feature Flags
```markdown
---
name: 'experimental-feature'
enabled: ${env:ENABLE_EXPERIMENTAL_FEATURES}
---
```

## Maintenance

### Regular Reviews
- **Monthly**: Review usage metrics, update based on feedback
- **Quarterly**: Major refactoring, consolidate duplicate patterns
- **Annually**: Comprehensive audit, deprecate unused customizations

### Deprecation Process
1. **Announce**: Notify team with deprecation timeline (30 days)
2. **Mark**: Add deprecation notice to customization
3. **Provide Alternative**: Document replacement approach
4. **Remove**: Delete after timeline expires
5. **Cleanup**: Remove from all repositories

### Version Strategy
```
v1.0.0 - Initial release
v1.1.0 - New features (backward compatible)
v1.1.1 - Bug fixes
v2.0.0 - Breaking changes (requires migration)
```

## Metrics to Track

- **Adoption Rate**: % of repos using customizations
- **Code Quality**: Test coverage, linting pass rate
- **Review Time**: Average PR review duration
- **Bug Rate**: Production bugs per sprint
- **Developer Satisfaction**: Quarterly surveys

---

**← Previous:** [Organization Setup](../advanced/org-level-setup.md)  
**→ Next:** [Troubleshooting](troubleshooting.md)
