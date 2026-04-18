# Example Projects

Real-world examples demonstrating GitHub Copilot customizations in production scenarios.

> [← Back to Home](../README.md)

---

## Overview

This directory contains complete example projects showing how to use Copilot customizations effectively.

## Available Examples

### 📋 [Spec-Driven API Project](spec-driven-api/) 🆕
**Technology**: Python, FastAPI, PostgreSQL, OpenAPI  
**Methodology**: Spec-Driven Development (SDD) + Test-Driven Development (TDD)  
**Complexity**: Intermediate to Advanced  
**Duration**: 12-18 hours to replicate

Production-ready API built using specification-first development:
- Complete SDD + TDD workflow demonstration
- OpenAPI 3.0 specification-first design
- 23 acceptance criteria with 100% test coverage
- FastAPI with layered architecture (routes → services → repositories)
- 92% code coverage with pytest
- Automated spec-code drift detection
- Zero production bugs (all caught in tests)

**Key Customizations**:
- Spec-first API design instructions
- OpenAPI spec generation prompts
- Tests from specification prompts
- Spec-to-implementation skill
- OpenAPI validation hooks

**Learning Outcomes**:
- How to write executable specifications
- Converting specs to tests (TDD Red-Green-Refactor)
- Maintaining spec-code alignment
- AI-assisted development with guardrails

---

### 🤖 [AI Agent Project](ai-agent-project/)
**Technology**: Python, LangChain, FastAPI, PostgreSQL  
**Complexity**: Advanced  
**Duration**: 10-15 hours to replicate

Complete AI agent application with:
- FastAPI backend with async endpoints
- LangChain agent with custom tools
- Database integration (PostgreSQL)
- Comprehensive Copilot customizations
- CI/CD pipeline with testing

**Key Customizations**:
- Python AI development standards
- Agent debugging skills
- Security review agent
- Automated testing hooks

---

### ☁️ [Cloud DevOps Project](cloud-devops-project/)
**Technology**: Terraform, Docker, AWS, Kubernetes  
**Complexity**: Advanced  
**Duration**: 8-12 hours to replicate

Multi-cloud infrastructure deployment with:
- Terraform infrastructure as code
- Dockerized microservices
- Kubernetes orchestration
- AWS/Azure deployment options
- Comprehensive monitoring

**Key Customizations**:
- Terraform standards instructions
- Cloud deployment skills
- DevOps specialist agent
- Infrastructure validation hooks

---

## Which Example Should I Start With?

### Choose based on your goals:

| Goal | Recommended Example | Why |
|------|---------------------|-----|
| **Learn SDD + TDD fundamentals** | [Spec-Driven API](spec-driven-api/) 🆕 | Shows complete specification-first workflow with tests |
| **Build AI/ML applications** | [AI Agent Project](ai-agent-project/) | Real-world LangChain integration |
| **Infrastructure automation** | [Cloud DevOps](cloud-devops-project/) | Terraform best practices |
| **API development** | [Spec-Driven API](spec-driven-api/) 🆕 | OpenAPI-first design with FastAPI |
| **Learn best practices** | Start with [Spec-Driven API](spec-driven-api/) 🆕 | Demonstrates SDD + TDD + AI workflow |

---

## Quick Start

### 1. Clone Example

```bash
# Choose an example
cd examples/ai-agent-project  # or cloud-devops-project

# Review structure
tree -L 2
cat README.md
```

### 2. Examine Customizations

```bash
# View customizations
ls .github/copilot/

# Read instructions
cat .github/copilot/instructions/*.instructions.md

# Check prompts
cat .github/copilot/prompts/*.prompt.md

# Review skills
cat .github/copilot/skills/*/SKILL.md
```

### 3. Test Customizations

```bash
# Open in VS Code
code .

# Trigger Copilot
# - Edit Python file → See instructions applied
# - Type "/scaffold-" → See prompts available
# - Save file → See hooks trigger
```

### 4. Adapt for Your Project

```bash
# Copy relevant customizations
cp examples/ai-agent-project/.github/copilot/instructions/python-ai.instructions.md \
   your-project/.github/copilot/instructions/

# Modify for your needs
vim your-project/.github/copilot/instructions/python-ai.instructions.md
```

## Learning Path

### Beginner → Intermediate
1. Start with **AI Agent Project**
2. Focus on Instructions and Prompts
3. Test with real code
4. Gradually add Skills

### Intermediate → Advanced
1. Study both example projects
2. Understand Agents and Hooks
3. Implement MCP integration
4. Deploy organization-wide

### Advanced
1. Create custom Skills and Agents
2. Build MCP servers for your tools
3. Design org-level setup
4. Contribute improvements

## What Each Example Demonstrates

### AI Agent Project Shows
✓ Python development best practices  
✓ FastAPI API design patterns  
✓ LangChain agent patterns  
✓ Database integration  
✓ Testing strategies (unit, integration, e2e)  
✓ Debugging AI agents  
✓ Security hardening  
✓ CI/CD for AI applications

### Cloud DevOps Project Shows
✓ Infrastructure as Code (Terraform)  
✓ Container orchestration  
✓ Multi-cloud deployment  
✓ Security scanning  
✓ Automated validation  
✓ Monitoring & observability  
✓ Rollback strategies  
✓ DevOps automation

## Customization Highlights

### Instructions Used
- `python-ai-standards.instructions.md` - Python & AI development
- `python-testing.instructions.md` - Testing standards
- `terraform-standards.instructions.md` - IaC standards
- `docker-kubernetes.instructions.md` - Container standards
- `api-design.instructions.md` - API design patterns

### Prompts Used
- `scaffold-fastapi-endpoint.prompt.md` - API scaffolding
- `scaffold-agent.prompt.md` - AI agent generation
- `generate-terraform-module.prompt.md` - IaC generation
- `generate-pytest-suite.prompt.md` - Test generation
- `create-deployment-workflow.prompt.md` - CI/CD setup

### Skills Used
- `api-integration-testing/` - API test automation
- `agent-debugging/` - AI agent debugging
- `cloud-deployment/` - Infrastructure deployment

### Agents Used
- `planner.agent.md` - Task decomposition
- `security-reviewer.agent.md` - Security analysis
- `devops-specialist.agent.md` - Infrastructure expertise
- `test-writer.agent.md` - Test generation

### Hooks Used
- `format-python.json` - Auto-format Python
- `security-scan.json` - Security validation
- `tf-validate.json` - Terraform validation

## Metrics & Results

### Before Customizations
- Code review time: 2-3 hours/PR
- Test coverage: 60-70%
- Security issues: 5-8 per sprint
- Documentation: Inconsistent

### After Customizations
- Code review time: 30-45 minutes/PR (60% reduction)
- Test coverage: 85-90%
- Security issues: 1-2 per sprint (75% reduction)
- Documentation: Auto-generated, consistent

## Extending Examples

### Add Your Own Customizations
1. Copy example to new directory
2. Add your team's patterns
3. Test with your codebase
4. Share with team

### Contribute Back
Found a useful pattern? Contribute it:
1. Create customization
2. Add to example project
3. Document in README
4. Submit PR

See [CONTRIBUTING.md](../CONTRIBUTING.md)

## Support

### Questions?
- Check example project READMEs
- Review [FAQ](../docs/best-practices/faq.md)
- See [Troubleshooting](../docs/best-practices/troubleshooting.md)

### Issues?
File issue with:
- Example project name
- Steps to reproduce
- Expected vs actual behavior
- Your environment details

---

**← Previous:** [FAQ](../docs/best-practices/faq.md)  
**→ Next:** Choose an example project to explore
