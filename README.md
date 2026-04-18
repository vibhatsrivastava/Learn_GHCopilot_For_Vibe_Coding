# GitHub Copilot Training for Developers

> **Master GitHub Copilot customizations with Spec-Driven Development (SDD) and Test-Driven Development (TDD) to supercharge your AI-assisted development workflow**

[![GitHub license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

## 🎯 Purpose

This repository provides **practical, hands-on documentation** for developers to effectively train and use GitHub Copilot customizations with **modern development methodologies**:

- 📋 **Spec-Driven Development (SDD)**: Write executable specifications that generate working implementations
- 🧪 **Test-Driven Development (TDD)**: Red-Green-Refactor cycle with AI assistance
- 🤖 **AI-Assisted Development**: Combine SDD + TDD + Copilot for maximum productivity

Whether you're starting a new project from scratch or joining an existing codebase, learn how to create instructions, prompts, skills, agents, and hooks that make Copilot truly productive.

**Target Audience**: Intermediate developers familiar with Copilot basics, ready to unlock advanced customization features and specification-first workflows.

**Technology Focus**: Examples centered on **Agentic AI development (Python)**, **Cloud/DevOps workflows**, and **API-first design**.

---

## 🎓 Development Methodologies

### Spec-Driven Development (SDD)
Transform your development process by making **specifications executable**:

```
Specification → OpenAPI → Models → Tests → Implementation → Validation
```

**Benefits**:
- ✅ Clear requirements shared across team
- ✅ AI agents generate correct code from specs
- ✅ Explore multiple implementations easily
- ✅ Specifications evolve with code

**Get Started**: [SDD Guide](docs/getting-started/spec-driven-development.md) | [SDD + TDD Integration](docs/scenarios/sdd-tdd-integration.md)

### Test-Driven Development (TDD)
Write tests first, implement second, refactor third:

```
Write Test (RED) → Implement Code (GREEN) → Refactor (REFACTOR)
```

**Benefits**:
- ✅ 80%+ code coverage by design
- ✅ Confident refactoring with safety nets
- ✅ Tests are living documentation
- ✅ Catch bugs early in development

**Get Started**: [TDD Templates](templates/prompts/generate-tests-from-spec.prompt.md)

### Combined SDD + TDD Workflow
The ultimate productivity boost: specifications guide AI, tests validate implementation.

**Learn More**: [Complete Integration Guide](docs/scenarios/sdd-tdd-integration.md)

---

## 📊 Customization Features at a Glance

| Feature | What It Does | When to Use | Complexity |
|---------|-------------|-------------|------------|
| **[Instructions](docs/features/01-instructions.md)** | Define coding standards & context | Project-wide conventions, language-specific rules | ⭐ Beginner |
| **[Prompts](docs/features/02-prompts.md)** | Create reusable slash commands | Repeatable tasks, scaffolding, code generation | ⭐⭐ Easy |
| **[Skills](docs/features/03-skills.md)** | Build multi-step workflows | Complex automation, team knowledge sharing | ⭐⭐⭐ Moderate |
| **[Agents](docs/features/04-agents.md)** | Specialized AI personas | Role-based workflows, tool restrictions | ⭐⭐⭐ Moderate |
| **[Hooks](docs/features/05-hooks.md)** | Automate lifecycle events | Code quality gates, security policies | ⭐⭐⭐⭐ Advanced |

---

## 🚀 Quick Start

### For Developers New to Advanced Workflows
1. **New to Copilot customizations?** → Start with [What are Customizations](docs/getting-started/what-are-customizations.md)
2. **Want to learn Spec-Driven Development?** → Read the [SDD Guide](docs/getting-started/spec-driven-development.md)
3. **Need a complete workflow?** → Follow [SDD + TDD Integration](docs/scenarios/sdd-tdd-integration.md)

### For Project Setup
4. **Starting a new project?** → Follow the [Starting from Scratch](docs/scenarios/starting-from-scratch.md) guide
5. **Joining an existing project?** → Read [Joining Existing Projects](docs/scenarios/joining-existing-project.md)
6. **Building an API?** → Use [Spec-First API Instructions](templates/instructions/spec-first-api-design.instructions.md)

---

## 📚 Documentation

### Getting Started
- [What are Customizations?](docs/getting-started/what-are-customizations.md) - Overview of all customization types
- [Spec-Driven Development Guide](docs/getting-started/spec-driven-development.md) - **NEW!** Learn SDD fundamentals
- [Prerequisites](docs/getting-started/prerequisites.md) - Setup requirements
- [Choosing the Right Tool](docs/getting-started/decision-tree.md) - Decision guide for selecting features

### Scenario Guides
- [SDD + TDD Integration](docs/scenarios/sdd-tdd-integration.md) - **NEW!** Combine specifications and tests
- [Starting from Scratch](docs/scenarios/starting-from-scratch.md) - Build customizations progressively for new projects
- [Joining Existing Projects](docs/scenarios/joining-existing-project.md) - Discover and use existing team customizations

### Feature Documentation
1. [**Instructions**](docs/features/01-instructions.md) - Coding standards and project context
2. [**Prompts**](docs/features/02-prompts.md) - Reusable slash commands
3. [**Skills**](docs/features/03-skills.md) - Multi-step portable workflows
4. [**Agents**](docs/features/04-agents.md) - Specialized AI personas
5. [**Hooks**](docs/features/05-hooks.md) - Lifecycle automation

### Advanced Topics
- [Model Context Protocol (MCP)](docs/advanced/mcp-integration.md) - Custom tool integration
- [Hook Deep Dive](docs/advanced/hooks-advanced.md) - Advanced automation patterns
- [Organization-level Setup](docs/advanced/org-level-setup.md) - Enterprise customization sharing

### Reference
- [Quick Reference](docs/reference/quick-reference.md) - Syntax cheat sheet
- [Best Practices](docs/reference/best-practices.md) - Recommended patterns
- [Troubleshooting](docs/reference/troubleshooting.md) - Common issues and solutions
- [FAQ](docs/reference/faq.md) - Frequently asked questions

---

## 📦 Templates & Examples

### Ready-to-Use Templates**Spec-First API Design** 🆕
- **[Prompts](templates/prompts/)** - FastAPI scaffolding, **OpenAPI Generation**, **Spec-to-Tests** 🆕, CI/CD workflows
- **[Skills](templates/skills/)** - API testing, **Spec-to-Implementation** 🆕, agent debugging, cloud deployment
- **[Agents](templates/agents/)** - Planner, security reviewer, DevOps specialist, test writer
- **[Hooks](templates/hooks/)** - Code formatting, security scanning, infrastructure validation

### Spec-Driven Development Templates
New templates for specification-first workflows:
- **[Spec-First API Design Instructions](templates/instructions/spec-first-api-design.instructions.md)** - OpenAPI-first development standards
- **[Generate OpenAPI Spec Prompt](templates/prompts/generate-openapi-spec.prompt.md)** - Create API contracts from requirements
- **[Generate Tests from Spec Prompt](templates/prompts/generate-tests-from-spec.prompt.md)** - Auto-generate test suites from acceptance criteria
- **[Spec-to-Implementation Skill](templates/skills/spec-to-implementation/)** - Complete workflow from spec to tested code
- **[Agents](templates/agents/)** - Planner, security reviewer, DevOps specialist, test writer
- **[Hooks](templates/hooks/)** - Code formatting, security scanning, infrastructure validation

### Complete Project Examples
See [`/examples`](examples/) for full project setups:
- **[Agentic AI Project](examples/ai-agent-project/)** - LangChain/LlamaIndex development setup
- **[Cloud/DevOps Project](examples/cloud-devops-project/)** - Infrastructure-as-Code workflow

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:
### GitHub Copilot
- [GitHub Copilot Documentation](https://docs.github.com/copilot)
- [Copilot Customization Guide](https://docs.github.com/copilot/customizing-copilot)
- [VS Code Copilot Extensions](https://marketplace.visualstudio.com/search?term=copilot&target=VSCode)
- [Agent Skills Standard](https://agentskills.io/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

### Spec-Driven Development
- [GitHub Spec Kit](https://github.com/github/spec-kit) - Official SDD toolkit
- [Spec-Driven Methodology](https://github.com/github/spec-kit/blob/main/spec-driven.md) - Complete guide
- [Spec Kit Website](https://speckit.org/) - Get started quickly
- [Developer Blog Post](https://developer.microsoft.com/blog/spec-driven-development-spec-kit) - Deep dive

### API Design & Testing
- [OpenAPI 3.0 Specification](https://swagger.io/specification/)
- [API Design Best Practices](https://swagger.io/resources/articles/best-practices-in-api-design/)
- [pytest Documentation](https://docs.pytest.org/)
- [FastAPI Documentation](https://fastapi.tiangolo.com

---

## 📖 Additional Resources

- [GitHub Copilot Documentation](https://docs.github.com/copilot)
- [VS Code Copilot Extensions](https://marketplace.visualstudio.com/search?term=copilot&target=VSCode)
- [Agent Skills Standard](https://agentskills.io/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

**Ready to boost your Copilot productivity?** Start with the [Getting Started Guide](docs/getting-started/README.md) 🚀