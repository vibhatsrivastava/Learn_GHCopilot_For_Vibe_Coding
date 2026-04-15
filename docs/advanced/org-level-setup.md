# Organization-Level Setup

Deploy GitHub Copilot customizations across teams with centralized management and compliance enforcement.

> [← Back to Advanced Topics](README.md)

---

## Overview

Organization-level setup enables:
- **Centralized Management**: Single source of truth for customizations
- **Team-Specific Overrides**: Tailored configurations per team
- **Compliance Enforcement**: Mandatory standards and security policies
- **Version Control**: Rollout strategies and rollback capabilities
- **Analytics & Monitoring**: Track usage and effectiveness

## Architecture

```
┌─────────────────────────────────────┐
│   Org Customizations Repository     │
│   github.com/org/copilot-config      │
├─────────────────────────────────────┤
│ ├── base/                            │ ← Org-wide defaults
│ ├── teams/                           │ ← Team-specific overrides
│ ├── compliance/                      │ ← Mandatory policies
│ └── rollout/                         │ ← Staged deployment configs
└─────────────────────────────────────┘
          ↓  (synchronized via)
┌─────────────────────────────────────┐
│   Team Repositories                  │
│   github.com/org/project-*           │
├─────────────────────────────────────┤
│ .github/copilot/ ← Symlinks/copies   │
│ User ~/.copilot/ ← Optional overrides│
└─────────────────────────────────────┘
```

## Repository Structure

### Centralized Config Repository

```
copilot-config/
├── README.md
├── base/
│   ├── instructions/
│   │   ├── coding-standards.instructions.md
│   │   ├── security-baseline.instructions.md
│   │   └── documentation.instructions.md
│   ├── prompts/
│   │   └── common-patterns.prompt.md
│   └── hooks/
│       ├── format-code.json
│       └── security-scan.json
├── teams/
│   ├── backend/
│   │   ├── instructions/
│   │   │   └── python-backend.instructions.md
│   │   └── agents/
│   │       └── api-specialist.agent.md
│   ├── frontend/
│   │   ├── instructions/
│   │   │   └── react-standards.instructions.md
│   │   └── prompts/
│   │       └── component-scaffold.prompt.md
│   └── devops/
│       ├── instructions/
│       │   └── terraform-standards.instructions.md
│       └── skills/
│           └── cloud-deployment/
├── compliance/
│   ├── mandatory.instructions.md
│   ├── security-hooks.json
│   └── audit-requirements.md
├── rollout/
│   ├── canary.yaml
│   ├── stable.yaml
│   └── beta.yaml
└── scripts/
    ├── sync.sh
    ├── validate.sh
    └── deploy.sh
```

## Setup Steps

### 1. Create Organizations Repository

```bash
# Create centralized repository
gh repo create org/copilot-config --public --description "Organization Copilot customizations"

cd copilot-config
mkdir -p base/{instructions,prompts,hooks} teams compliance rollout scripts

# Initialize with base customizations
cp templates/* base/
git add .
git commit -m "Initial org customize customizations"
git push
```

### 2. Configure Base Customizations

Create `base/instructions/coding-standards.instructions.md`:

```markdown
---
name: 'Organization Coding Standards'
priority: 1000
mandatory: true
---

# Organization-Wide Coding Standards

**MANDATORY**: These standards must be followed in all code.

## General Principles
- Write clean, readable, maintainable code
- Follow DRY (Don't Repeat Yourself)
- Use meaningful names for variables and functions
- Add comments for complex logic

## Language-Specific Standards
### Python
- Follow PEP 8 style guide
- Use type hints for all functions
- Docstrings required for all public functions
- Maximum line length: 88 characters (Black format)

### JavaScript/TypeScript
- Use ESLint with company config
- Prefer const over let, never var
- Use async/await over promises
- TypeScript strict mode enabled

## Security Requirements
- Never commit secrets or credentials
- Validate all user inputs
- Use parameterized queries (no SQL injection)
- Apply principle of least privilege

## Testing Requirements
- Minimum 80% code coverage
- Unit tests for all business logic
- Integration tests for API endpoints
- Test error conditions and edge cases
```

### 3. Create Team-Specific Overrides

Backend team config (`teams/backend/instructions/python-backend.instructions.md`):

```markdown
---
name: 'Backend Team Python Standards'
priority: 900
applyTo:
  - 'services/**/*.py'
  - 'api/**/*.py'
---

# Backend Team Python Standards

Extends organization standards with backend-specific requirements.

## Framework: FastAPI
- Use Pydantic models for request/response validation
- Implement proper error handlers
- Add OpenAPI documentation for all endpoints
- Use dependency injection for database sessions

## Testing
- Use pytest with pytest-asyncio
- Mock external dependencies
- Test database interactions with test database
- Minimum 85% coverage for backend services

## Performance
- Implement connection pooling
- Use async operations for I/O
- Add caching for expensive queries
- Monitor endpoint latency
```

### 4. Enforce Compliance

Create `compliance/mandatory.instructions.md`:

```markdown
---
name: 'Security Compliance'
priority: 2000
mandatory: true
enforcementLevel: 'blocking'
---

# Mandatory Security Compliance

**ENFORCEMENT**: Violations block code acceptance.

## Authentication & Authorization
- All API endpoints require authentication
- Implement role-based access control
- Use JWT tokens with 15-minute expiry
- Rotate secrets every 90 days

## Data Protection
- Encrypt sensitive data at rest
- Use TLS 1.3 for data in transit
- No PII in logs
- Implement data retention policies

## Audit & Logging
- Log all authentication attempts
- Log all data access
- Maintain audit trail for 1 year
- Alert on suspicious activity
```

Create `compliance/security-hooks.json`:

```json
{
  "name": "mandatory-security-scan",
  "description": "Required security scanning for all code changes",
  "mandatory": true,
  "triggers": [{"event": "beforeAcceptChanges"}],
  "actions": [
    {
      "type": "command",
      "command": "bandit",
      "args": ["-r", "${file}", "--severity-level", "high"],
      "continueOnError": false,
      "description": "Scan for high severity security issues"
    },
    {
      "type": "conditional",
      "condition": "${command.exitCode} != 0",
      "actions": [{
        "type": "abort",
        "message": "Security scan failed - fix issues before proceeding"
      }]
    }
  ]
}
```

### 5. Implement Deployment Strategy

Create `rollout/canary.yaml`:

```yaml
name: Canary Rollout
description: Test with 10% of users before full deployment

phases:
  - name: canary
    percentage: 10
    duration: 2d
    teams:
      - backend-core
      - platform-eng
    monitoring:
      errorRateThreshold: 0.01
      rollbackOnFailure: true
  
  - name: general
    percentage: 100
    duration: permanent
    requires:
      - canary-success

rollback:
  automatic: true
  conditions:
    - errorRate > 0.05
    - userReports > 5
  notification:
    slack: '#copilot-alerts'
    email: 'devops@company.com'
```

### 6. Create Deployment Scripts

Create `scripts/sync.sh`:

```bash
#!/bin/bash
# Sync org customizations to team repositories

set -e

ORG="myorg"
CONFIG_REPO="copilot-config"
TEAMS=("backend" "frontend" "devops")

echo "Syncing Copilot customizations..."

# For each team repository
for team in "${TEAMS[@]}"; do
  echo "Processing $team team..."
  
  # Get list of team repositories
  repos=$(gh repo list "$ORG" --topic "$team" --json name -q '.[].name')
  
  for repo in $repos; do
    echo "  → Syncing $repo..."
    
    # Clone repository
    gh repo clone "$ORG/$repo" "/tmp/$repo"
    cd "/tmp/$repo"
    
    # Create .github/copilot directory
    mkdir -p .github/copilot
    
    # Copy base customizations
    rsync -av "../../$CONFIG_REPO/base/" .github/copilot/
    
    # Copy team-specific customizations
    if [ -d "../../$CONFIG_REPO/teams/$team" ]; then
      rsync -av "../../$CONFIG_REPO/teams/$team/" .github/copilot/
    fi
    
    # Copy mandatory compliance
    rsync -av "../../$CONFIG_REPO/compliance/" .github/copilot/compliance/
    
    # Commit and push
    git add .github/copilot
    if git diff --staged --quiet; then
      echo "    No changes"
    else
      git commit -m "Update Copilot customizations from org config"
      git push
      echo "    ✓ Updated"
    fi
    
    cd -
    rm -rf "/tmp/$repo"
  done
done

echo "✓ Sync complete"
```

Create `scripts/validate.sh`:

```bash
#!/bin/bash
# Validate customization files

set -e

echo "Validating customizations..."

# Check YAML frontmatter
for file in $(find . -name "*.instructions.md" -o -name "*.prompt.md" -o -name "*.agent.md"); do
  echo "Checking $file..."
  
  # Extract frontmatter and validate
  python3 -c "
import yaml
import sys

with open('$file') as f:
    content = f.read()
    if content.startswith('---'):
        frontmatter = content.split('---')[1]
        try:
            yaml.safe_load(frontmatter)
            print('  ✓ Valid YAML')
        except yaml.YAMLError as e:
            print(f'  ✗ Invalid YAML: {e}')
            sys.exit(1)
"
done

# Validate JSON hooks
for file in $(find . -name "*.json"); do
  echo "Checking $file..."
  python3 -m json.tool "$file" > /dev/null && echo "  ✓ Valid JSON"
done

echo "✓ Validation complete"
```

## Team Configuration

### Team Repositories

Each team repository includes:

```
project-repo/
├── .github/
│   └── copilot/
│       ├── instructions/       ← Base + team overrides
│       ├── prompts/            ← Team-specific prompts
│       ├── skills/             ← Team-specific skills
│       ├── agents/             ← Team-specific agents
│       ├── hooks/              ← Base + team hooks
│       └── compliance/         ← Mandatory compliance (synced)
└── .copilot-config.json       ← Override settings
```

### Configuration Precedence

1. **Mandatory Compliance** (priority 2000+) - Cannot be overridden
2. **Org Base** (priority 1000) - Org-wide defaults
3. **Team Overrides** (priority 900) - Team-specific
4. **Project Local** (priority 500) - Project-specific
5. **User Personal** (priority 100) - Individual developer

## Monitoring & Analytics

### Track Adoption

```python
# scripts/analytics.py
import requests
from collections import Counter

def analyze_usage(org, token):
    """Analyze Copilot customization usage across org."""
    
    repos = get_org_repos(org, token)
    stats = {
        'total_repos': len(repos),
        'with_customizations': 0,
        'customization_types': Counter(),
        'compliance_status': []
    }
    
    for repo in repos:
        config_path = f".github/copilot/"
        if repo_has_path(repo, config_path):
            stats['with_customizations'] += 1
            
            # Count customization types
            if repo_has_path(repo, f"{config_path}instructions/"):
                stats['customization_types']['instructions'] += 1
            if repo_has_path(repo, f"{config_path}skills/"):
                stats['customization_types']['skills'] += 1
            
            # Check compliance
            has_compliance = repo_has_path(repo, f"{config_path}compliance/")
            stats['compliance_status'].append({
                'repo': repo,
                'compliant': has_compliance
            })
    
    return stats

# Generate report
stats = analyze_usage('myorg', 'ghp_token')
print(f"Adoption: {stats['with_customizations']}/{stats['total_repos']} repos")
print(f"Compliance: {sum(1 for r in stats['compliance_status'] if r['compliant'])}")
```

### Monitor Effectiveness

```python
# Track code quality improvements
def measure_impact(before_date, after_date):
    metrics = {
        'test_coverage': compare_coverage(before_date, after_date),
        'security_issues': compare_security(before_date, after_date),
        'code_review_time': compare_review_time(before_date, after_date),
        'bug_rate': compare_bugs(before_date, after_date)
    }
    
    return metrics
```

## Migration Strategy

### Phase 1: Pilot (Week 1-2)
- Select 2-3 pilot teams
- Deploy base customizations
- Gather feedback
- Iterate on configurations

### Phase 2: Gradual Rollout (Week 3-6)
- Deploy to 25% of teams
- Monitor adoption and issues
- Provide training and support
- Refine based on feedback

### Phase 3: Full Deployment (Week 7-8)
- Deploy to all teams
- Make compliance mandatory
- Continuous monitoring
- Regular updates

### Phase 4: Optimization (Ongoing)
- Analyze usage patterns
- Measure effectiveness
- Update customizations
- Share best practices

## Best Practices

✓ **Version control everything** - Track all changes  
✓ **Test before deploying** - Validate in pilot teams  
✓ **Document clearly** - Explain purpose and usage  
✓ **Monitor adoption** - Track usage metrics  
✓ **Gather feedback** - Continuous improvement  
✓ **Automate deployment** - Use scripts for updates  
✓ **Enforce compliance** - Make critical standards mandatory  
✓ **Provide training** - Help teams adopt effectively

## Troubleshooting

### Configuration Conflicts

```bash
# Check precedence
copilot-config debug --show-precedence

# View effective configuration
copilot-config show --effective --file src/main.py
```

### Sync Issues

```bash
# Force re-sync
./scripts/sync.sh --force

# Validate sync status
./scripts/validate.sh --check-all-repos
```

### Compliance Violations

```bash
# Check compliance status
./scripts/compliance-check.sh --repo myorg/project

# Generate compliance report
./scripts/compliance-report.sh --org myorg --output report.html
```

---

**← Previous:** [Hooks Deep Dive](hooks-deep-dive.md)  
**→ Next:** [Best Practices](../best-practices/README.md)
