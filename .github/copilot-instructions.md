# GitHub Copilot Workspace Instructions

This repository teaches developers how to master GitHub Copilot customizations with a focus on **Spec-Driven Development (SDD)**, **Test-Driven Development (TDD)**, and **AI-assisted development best practices**.

## Project Principles

### 1. Specification-First Development
- Write executable specifications before implementation
- Use OpenAPI/Swagger for API contracts
- Define behavior with acceptance criteria
- Validate specifications before coding
- Keep specs synchronized with code

### 2. Test-Driven Development (TDD)
- Write tests before implementation (Red-Green-Refactor)
- Achieve minimum 80% code coverage
- Use AAA pattern (Arrange-Act-Assert)
- Automate test execution in CI/CD
- Document test scenarios

### 3. AI-Assisted Development
- Leverage Copilot customizations (instructions, prompts, skills, agents, hooks)
- Progressive enhancement: start simple, iterate
- Always review AI-generated code
- Use specifications and tests as guardrails
- Combine SDD + TDD + AI for maximum productivity

### 4. Code Quality Standards
- Apply consistent formatting (Black for Python, Prettier for JS/TS)
- Enforce security scanning (Bandit, ESLint security plugins)
- Run static analysis and linting
- Review code for maintainability
- Document architecture decisions

### 5. Documentation-Driven Collaboration
- Keep README files current
- Document all customizations with examples
- Provide step-by-step guides for common workflows
- Link to official docs, don't duplicate

## Coding Standards by Language

### Python
- Follow PEP 8 style guide
- Use type hints for all public APIs
- Apply docstrings (Google style)
- Prefer `pathlib` over `os.path`
- Use `pytest` for testing with fixtures
- Virtual environments required (`.venv/`)

### TypeScript/JavaScript
- Use strict TypeScript mode
- Prefer functional patterns
- Apply ESLint with Airbnb config
- Use Jest for testing
- Document complex types

### Terraform/IaC
- Use consistent naming conventions
- Organize by resource type
- Apply remote state management
- Validate before apply
- Document module inputs/outputs

## Workflow Integration

### Spec-Driven Development Workflow
1. **Constitution** — Establish project principles
2. **Specification** — Define requirements clearly (what and why)
3. **Clarification** — Resolve ambiguities through structured questions
4. **Planning** — Choose tech stack and architecture (how)
5. **Tasks** — Break down into actionable items
6. **Analysis** — Verify cross-artifact consistency
7. **Implementation** — Generate working code from specs

### TDD Integration with SDD
1. Write specification with acceptance criteria
2. Generate test scaffolds from specification
3. Write failing tests (Red)
4. Implement minimal code to pass (Green)
5. Refactor with confidence (Refactor)
6. Update specification if requirements evolve

### AI-Assisted Development Flow
1. Start with clear specifications
2. Use Copilot prompts to scaffold
3. Let Copilot generate tests from specs
4. Review and refine AI suggestions
5. Validate against specifications
6. Automate quality gates with hooks

## File Organization

```
.github/
├── copilot-instructions.md    # This file
├── instructions/              # Code standards and conventions
├── prompts/                   # Reusable slash commands
├── agents/                    # Specialized AI personas
├── skills/                    # Multi-step workflows
└── hooks/                     # Lifecycle automation
```

## Best Practices for Contributors

### When Creating Customizations
- Start with instructions for always-on standards
- Use prompts for repeatable scaffolding tasks
- Build skills for complex multi-step workflows
- Create agents for role-based tool restrictions
- Add hooks for quality gates and automation

### When Adding Documentation
- Follow existing structure (getting-started, features, scenarios, advanced, reference)
- Provide practical examples with real code
- Link to official docs instead of duplicating
- Keep guides concise and actionable
- Test all code examples

### When Contributing Templates
- Include comprehensive YAML frontmatter
- Add detailed descriptions with use cases
- Provide before/after examples
- Test with multiple AI agents
- Document prerequisites and dependencies

## Tool Restrictions

### Security-Sensitive Operations
When working with:
- Production deployments
- Security configurations
- Credential management
- Data migrations

**Always** require human review before execution.

### Code Generation
- Validate generated API specs against OpenAPI standards
- Run security scans on generated code
- Verify test coverage meets thresholds
- Check for license compliance

## Quality Gates (Automated via Hooks)

- ✅ Code formatting (Black, Prettier)
- ✅ Security scanning (Bandit, npm audit)
- ✅ Infrastructure validation (terraform validate, tflint)
- ✅ API specification validation (OpenAPI/Swagger lint)
- ✅ Test coverage enforcement (minimum 80%)

## Learning Resources

### Spec-Driven Development
- [Spec Kit Documentation](https://github.com/github/spec-kit)
- [Spec-Driven Methodology](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- [Developer Blog Post](https://developer.microsoft.com/blog/spec-driven-development-spec-kit)

### Test-Driven Development
- [Kent Beck - TDD by Example](https://www.oreilly.com/library/view/test-driven-development/0321146530/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Python Testing Best Practices](https://testdriven.io/blog/testing-best-practices/)

### GitHub Copilot
- [Official Documentation](https://docs.github.com/copilot)
- [Customization Guide](https://docs.github.com/copilot/customizing-copilot)
- [Agent Skills Standard](https://agentskills.io/)

## Contribution Guidelines

See [CONTRIBUTING.md](../CONTRIBUTING.md) for:
- Code of conduct
- Pull request process
- Commit message conventions
- Review requirements
- Testing expectations

---

**Remember**: Specifications are executable. Tests are documentation. AI is your pair programmer. Quality is everyone's responsibility.
