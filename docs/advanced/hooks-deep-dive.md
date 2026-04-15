# Hooks Deep Dive

Advanced patterns for automated workflows, validation, and code quality enforcement.

> [← Back to Advanced Topics](README.md)

---

## Hook Execution Lifecycle

### Complete Flow

```
1. Trigger Event Occurs
   ↓
2. File Pattern Matching
   ↓
3. Condition Evaluation
   ↓
4. Pre-Action Setup
   ↓
5. Action Execution (Sequential)
   ↓
6. Post-Action Processing
   ↓
7. Result Handling
   ↓
8. Cleanup
```

### Event Types

| Event | When Triggered | Use Cases |
|-------|---------------|-----------|
| `beforeAcceptChanges` | Before Copilot suggestions applied | Format, validate, scan |
| `afterAcceptChanges` | After suggestions applied | Test, commit, notify |
| `beforeFileOpen` | When file is opened | Load context, initialize |
| `onFileSave` | When file is saved | Auto-format, validate |
| `beforeCommit` | Before git commit | Pre-commit checks |

## Advanced Patterns

### 1. Conditional Execution

Execute actions based on runtime conditions:

```json
{
  "name": "conditional-validation",
  "triggers": [{
    "event": "beforeAcceptChanges",
    "filePatterns": ["**/*.py"]
  }],
  "actions": [
    {
      "type": "conditional",
      "condition": "${fileSize} > 1000",
      "actions": [{
        "type": "command",
        "command": "black",
        "args": ["${file}"],
        "description": "Format large files only"
      }]
    },
    {
      "type": "conditional",
      "condition": "${fileName}.includes('test_')",
      "actions": [{
        "type": "command",
        "command": "pytest",
        "args": ["${file}", "-v"],
        "description": "Run tests if test file modified"
      }]
    }
  ]
}
```

### 2. Multi-Tool Validation Chain

Chain multiple validation tools with result aggregation:

```json
{
  "name": "python-quality-chain",
  "triggers": [{
    "event": "beforeAcceptChanges",
    "filePatterns": ["**/*.py"]
  }],
  "actions": [
    {
      "type": "command",
      "command": "black",
      "args": ["--check", "${file}"],
      "id": "format-check",
      "continueOnError": true
    },
    {
      "type": "command",
      "command": "isort",
      "args": ["--check-only", "${file}"],
      "id": "import-check",
      "continueOnError": true
    },
    {
      "type": "command",
      "command": "mypy",
      "args": ["${file}"],
      "id": "type-check",
      "continueOnError": true
    },
    {
      "type": "command",
      "command": "bandit",
      "args": ["-r", "${file}"],
      "id": "security-check",
      "continueOnError": true
    },
    {
      "type": "script",
      "scriptPath": ".github/scripts/aggregate-results.py",
      "args": [
        "--format", "${action:format-check.exitCode}",
        "--imports", "${action:import-check.exitCode}",
        "--types", "${action:type-check.exitCode}",
        "--security", "${action:security-check.exitCode}"
      ],
      "description": "Aggregate validation results"
    },
    {
      "type": "conditional",
      "condition": "${action:aggregate.exitCode} != 0",
      "actions": [{
        "type": "prompt",
        "message": "Quality checks failed. Review issues or proceed?",
        "options": ["Review", "Fix Automatically", "Proceed", "Cancel"],
        "handlers": {
          "Fix Automatically": [
            {"type": "command", "command": "black", "args": ["${file}"]},
            {"type": "command", "command": "isort", "args": ["${file}"]}
          ]
        }
      }]
    }
  ]
}
```

### 3. Parallel Execution

Run independent checks in parallel for speed:

```json
{
  "name": "parallel-checks",
  "actions": [
    {
      "type": "parallel",
      "maxConcurrency": 4,
      "actions": [
        {
          "type": "command",
          "command": "eslint",
          "args": ["${file}"]
        },
        {
          "type": "command",
          "command": "prettier",
          "args": ["--check", "${file}"]
        },
        {
          "type": "command",
          "command": "npm",
          "args": ["audit"]
        },
        {
          "type": "script",
          "scriptPath": ".github/scripts/custom-lint.js",
          "args": ["${file}"]
        }
      ],
      "waitForAll": true,
      "continueOnError": false
    }
  ]
}
```

### 4. Dynamic Configuration

Load configuration dynamically based on context:

```json
{
  "name": "dynamic-validation",
  "actions": [
    {
      "type": "script",
      "scriptPath": ".github/scripts/determine-validation.py",
      "args": ["${file}", "${branch}"],
      "output": "validationConfig"
    },
    {
      "type": "conditional",
      "condition": "${validationConfig.requiresStrict}",
      "actions": [{
        "type": "command",
        "command": "${validationConfig.tool}",
        "args": "${validationConfig.strictArgs}"
      }]
    }
  ]
}
```

## Error Handling Strategies

### Strategy 1: Graceful Degradation

Continue with warnings if non-critical tools fail:

```json
{
  "actions": [
    {
      "type": "command",
      "command": "optional-linter",
      "continueOnError": true,
      "onError": {
        "type": "notification",
        "message": "Optional lint check skipped",
        "level": "info"
      }
    },
    {
      "type": "command",
      "command": "critical-validator",
      "continueOnError": false,
      "onError": {
        "type": "abort",
        "message": "Critical validation failed"
      }
    }
  ]
}
```

### Strategy 2: Retry with Backoff

Retry failed operations with exponential backoff:

```json
{
  "actions": [
    {
      "type": "command",
      "command": "flaky-tool",
      "retry": {
        "maxAttempts": 3,
        "backoff": "exponential",
        "initialDelay": 1000,
        "maxDelay": 10000
      }
    }
  ]
}
```

### Strategy 3: Fallback Actions

Use alternative tools if primary fails:

```json
{
  "actions": [
    {
      "type": "command",
      "command": "primary-tool",
      "fallback": [
        {
          "type": "command",
          "command": "secondary-tool",
          "description": "Fallback to secondary tool"
        }
      ]
    }
  ]
}
```

## Performance Optimization

### Caching Results

```json
{
  "name": "cached-validation",
  "actions": [
    {
      "type": "command",
      "command": "expensive-tool",
      "cache": {
        "enabled": true,
        "key": "${fileHash}",
        "ttl": 3600,
        "storage": "filesystem",
        "path": "${workspaceFolder}/.cache/hooks"
      }
    }
  ]
}
```

### Incremental Validation

Only validate changed files:

```json
{
  "name": "incremental-validation",
  "actions": [
    {
      "type": "script",
      "scriptPath": ".github/scripts/get-changed-files.sh",
      "output": "changedFiles"
    },
    {
      "type": "foreach",
      "items": "${changedFiles}",
      "action": {
        "type": "command",
        "command": "validator",
        "args": ["${item}"]
      }
    }
  ]
}
```

### Timeout Management

```json
{
  "actions": [
    {
      "type": "command",
      "command": "long-running-tool",
      "timeout": 30000,
      "onTimeout": {
        "type": "notification",
        "message": "Validation timeout - skipping",
        "level": "warning"
      }
    }
  ]
}
```

## Custom Hook Scripts

### Python Script Example

```python
# .github/scripts/custom-validator.py
import sys
import json
import re
from pathlib import Path

def validate_file(file_path: str) -> dict:
    """
    Custom validation logic.
    
    Returns:
        dict with 'success', 'errors', 'warnings'
    """
    errors = []
    warnings = []
    
    content = Path(file_path).read_text()
    
    # Check for TODO comments
    if 'TODO' in content:
        warnings.append("File contains TODO comments")
    
    # Check for hardcoded secrets
    secret_patterns = [
        r'password\s*=\s*["\'](.+)["\']',
        r'api[_-]?key\s*=\s*["\'](.+)["\']',
    ]
    for pattern in secret_patterns:
        if re.search(pattern, content, re.IGNORECASE):
            errors.append(f"Potential hardcoded secret found: {pattern}")
    
    # Check file size
    if Path(file_path).stat().st_size > 10000:
        warnings.append("File is larger than 10KB")
    
    return {
        'success': len(errors) == 0,
        'errors': errors,
        'warnings': warnings,
        'file': file_path
    }

if __name__ == '__main__':
    result = validate_file(sys.argv[1])
    print(json.dumps(result))
    sys.exit(0 if result['success'] else 1)
```

### JavaScript Script Example

```javascript
// .github/scripts/custom-validator.js
const fs = require('fs');
const path = require('path');

function validateFile(filePath) {
  const content = fs.readFileSync(filePath, 'utf8');
  const errors = [];
  const warnings = [];
  
  // Check for console.log statements
  if (content.includes('console.log')) {
    warnings.push('File contains console.log statements');
  }
  
  // Check for eval usage
  if (content.includes('eval(')) {
    errors.push('Dangerous eval() usage detected');
  }
  
  // Check complexity
  const lines = content.split('\n').length;
  if (lines > 500) {
    warnings.push(`File has ${lines} lines - consider refactoring`);
  }
  
  return {
    success: errors.length === 0,
    errors,
    warnings,
    file: filePath
  };
}

const result = validateFile(process.argv[2]);
console.log(JSON.stringify(result));
process.exit(result.success ? 0 : 1);
```

## Integration Examples

### Pre-Commit Hook Integration

```json
{
  "name": "pre-commit-validation",
  "triggers": [{
    "event": "beforeCommit"
  }],
  "actions": [
    {
      "type": "command",
      "command": "git",
      "args": ["diff", "--cached", "--name-only"],
      "output": "stagedFiles"
    },
    {
      "type": "foreach",
      "items": "${stagedFiles}",
      "action": {
        "type": "conditional",
        "condition": "${item}.endsWith('.py')",
        "actions": [
          {"type": "command", "command": "black", "args": ["${item}"]},
          {"type": "command", "command": "isort", "args": ["${item}"]},
          {"type": "command", "command": "git", "args": ["add", "${item}"]}
        ]
      }
    }
  ]
}
```

### CI/CD Integration

```json
{
  "name": "ci-validation",
  "triggers": [{
    "event": "beforeAcceptChanges"
  }],
  "actions": [
    {
      "type": "conditional",
      "condition": "${env:CI} == 'true'",
      "actions": [
        {
          "type": "command",
          "command": "npm",
          "args": ["run", "ci"],
          "description": "Run full CI validation in CI environment"
        }
      ]
    }
  ]
}
```

## Testing Hooks

### Dry Run Mode

```bash
# Test hook without applying changes
copilot-hook test format-python --dry-run --file src/main.py

# Validate all hooks
copilot-hook validate --all

# Test specific event
copilot-hook test --event beforeAcceptChanges --file test.py
```

### Debug Mode

```json
{
  "name": "debug-hook",
  "debug": true,
  "logging": {
    "level": "debug",
    "file": "${workspaceFolder}/.logs/hooks-debug.log"
  },
  "actions": [
    {
      "type": "command",
      "command": "echo",
      "args": ["File: ${file}", "Event: ${event}"],
      "debug": {
        "logInput": true,
        "logOutput": true,
        "logTiming": true
      }
    }
  ]
}
```

## Best Practices

✓ **Keep hooks fast** (< 2s for most operations)  
✓ **Use caching** for expensive operations  
✓ **Fail fast** for critical validations  
✓ **Provide clear feedback** with notifications  
✓ **Test thoroughly** before deployment  
✓ **Document behavior** in hook descriptions  
✓ **Handle errors gracefully** with fallbacks  
✓ **Version control** hook configurations  
✓ **Monitor performance** and adjust timeouts

## Troubleshooting

### Hook Not Triggering

1. Check file patterns match
2. Verify trigger event is correct
3. Check condition evaluation
4. Enable debug logging

### Slow Performance

1. Add caching for repeated operations
2. Use parallel execution где possible
3. Implement incremental validation
4. Set appropriate timeouts

### Intermittent Failures

1. Add retry logic with backoff
2. Implement fallback actions
3. Check for race conditions
4. Review dependency conflicts

---

**← Previous:** [MCP Integration](mcp-integration.md)  
**→ Next:** [Organization-Level Setup](org-level-setup.md)
