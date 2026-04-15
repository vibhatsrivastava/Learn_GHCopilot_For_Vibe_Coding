# Troubleshooting Guide

Common issues and solutions for GitHub Copilot customizations.

> [← Back to Best Practices](README.md)

---

## Customizations Not Loading

### Symptom
Copilot doesn't seem to use your customizations.

### Debugging Steps
1. **Check File Location**
   ```bash
   # Workspace-level (preferred)
   ls .github/copilot/instructions/
   
   # User-level
   ls ~/.copilot/instructions/
   ```

2. **Validate YAML Frontmatter**
   ```bash
   # Use Python to validate
   python3 -c "
   import yaml
   with open('.github/copilot/instructions/my-file.instructions.md') as f:
       content = f.read()
       yaml.safe_load(content.split('---')[1])
   "
   ```

3. **Check applyTo Patterns**
   ```markdown
   ---
   applyTo:
     - '**/*.py'  # ✓ Correct
     # - *.py     # ✗ Wrong (no glob)
   ---
   ```

4. **Reload VS Code**
   - Cmd/Ctrl + Shift + P → "Reload Window"

### Solutions
- **Missing frontmatter**: Add `---` delimiters around YAML
- **Wrong file extension**: Use `.instructions.md`, not `.md`
- **Invalid globpatterns**: Use `**/*.ext` for recursion
- **Priority conflicts**: Higher priority (2000) overrides lower (100)

---

## Instructions Not Applied

### Symptom
Copilot generates code that ignores your instructions.

### Causes & Fixes

#### 1. Too Vague
❌ **Problem**: "Write good code"  
✅ **Solution**: "Use FastAPI with Pydantic models for request validation. Include type hints and docstrings."

#### 2. Conflicting Instructions
❌ **Problem**: 
```markdown
# File 1: use tabs
# File 2: use spaces
```
✅ **Solution**: Use priority to resolve conflicts, or remove one

#### 3. File Doesn't Match applyTo
❌ **Problem**: 
```markdown
applyTo: ['src/**/*.py']
# Working in tests/test.py (doesn't match)
```
✅ **Solution**: Adjust pattern: `['**/*.py']`

#### 4. Context Window Limit
❌ **Problem**: Too many large instruction files  
✅ **Solution**: Keep instructions under 200 lines, focused

---

## Prompts Not Working

### Symptom
Prompt variables don't substitute correctly.

### Debugging
```markdown
# Check variable syntax
${input:varName:defaultValue}  # ✓ Correct
${varName}                     # ✗ Missing input:
{varName}                      # ✗ Wrong syntax
```

### Common Issues

#### 1. Missing Default Values
❌ **Problem**: `${input:apiName}`  
✅ **Solution**: `${input:apiName:UserAPI}`

#### 2. Invalid Variable Names
❌ **Problem**: `${input:api-name}`  
✅ **Solution**: `${input:apiName}` (use camelCase)

#### 3. Escaped Template Code
❌ **Problem**: Variables in code blocks not escaped  
✅ **Solution**: Use `$$` or escape: `\${var}`

---

## Skills Not Executing

### Symptom
Skill invoked but doesn't run properly.

### Check Skill Configuration
```markdown
---
name: 'my-skill'              # ✓ Required
description: '...'            # ✓ Required
user-invocable: true          # ✓ Required for manual invocation
---
```

### Common Issues

#### 1. Missing Tools
```markdown
---
tools:
  - 'read_file'      # ✓ Available
  - 'custom_tool'    # ✗ Not available
---
```
**Solution**: Check available tools: `copilot tools list`

#### 2. Step Dependencies
```markdown
# Step 2 depends on Step 1 completing
Step 1: Load data → output to ${data}
Step 2: Process ${data} → ...
```
**Solution**: Ensure output variables are correctly referenced

#### 3. File Paths
❌ **Problem**: Absolute paths won't work across systems  
✅ **Solution**: Use workspace-relative: `${workspaceFolder}/src/`

---

## Agents Not Responding Correctly

### Symptom
Agent gives incorrect or inconsistent responses.

### Debugging

#### 1. Check Temperature
❌ **Too High**: `temperature: 1.0` (too creative/random)  
✅ **Optimal**: `temperature: 0.2-0.4` (consistent)

#### 2. Verify Tools
```markdown
---
tools:
  - 'read_file'
  - 'grep_search'
  # Make sure agent has tools it needs
---
```

#### 3. Review System Prompt
```markdown
# Be specific about agent role
You are an expert **security reviewer**...  # ✓ Clear
You help with various tasks...              # ✗ Vague
```

#### 4. Check applyTo Scope
```markdown
---
applyTo:
  - '**/*.py'     # Only invoked for Python files
---
```

---

## Hooks Not Triggering

### Symptom
Hook configured but doesn't run.

### Debugging

#### 1. Check Trigger Event
```json
{
  "triggers": [{
    "event": "beforeAcceptChanges",  // Check spelling
    "filePatterns": ["**/*.py"]
  }]
}
```

#### 2. Verify File Patterns
```json
{
  "filePatterns": [
    "**/*.py",      // ✓ Matches all Python files
    "*.py"          // ✗ Only root directory
  ]
}
```

#### 3. Check Command Availability
```bash
# Test command exists
which black
which terraform

# Test command works
black --version
```

#### 4. Review Conditions
```json
{
  "condition": "${fileSize} > 1000",  // Check syntax
  "actions": [...]
}
```

### Performance Issues
```json
{
  "actions": [{
    "timeout": 10000,     // ✓ Set timeout
    "continueOnError": true  // ✓ Don't block on failure
  }]
}
```

---

## MCP Servers Not Connecting

### Symptom
MCP tools not available to Copilot.

### Debugging

#### 1. Check Server Status
```bash
mcp status
mcp logs filesystem
```

#### 2. Verify Configuration
```json
{
  "mcp": {
    "servers": {
      "filesystem": {
        "command": "mcp-server-filesystem",  // Check command exists
        "args": ["--root", "${workspaceFolder}"]
      }
    }
  }
}
```

#### 3. Test Server Manually
```bash
# Start server manually
mcp-server-filesystem --root /path/to/project --test
```

#### 4. Check Logs
```bash
tail -f ~/.copilot/mcp/logs/filesystem.log
```

### Common Fixes
- **Command not found**: Install server: `npm install -g mcp-server-*`
- **Permission denied**: Check file/directory permissions
- **Connection refused**: Verify port not already in use
- **Timeout**: Increase timeout in configuration

---

## Performance Problems

### Symptom
Copilot slow or unresponsive with customizations.

### Diagnostics

#### 1. Check Instruction Size
```bash
# Find large instruction files
find .github/copilot -name "*.md" -exec wc -l {} \; | sort -rn
```

**Solution**: Keep each instruction under 200 lines

#### 2. Profile Hook Execution
```json
{
  "name": "slow-hook",
  "debug": true,
  "logging": {
    "level": "debug",
    "file": "${workspaceFolder}/.logs/hook-performance.log"
  }
}
```

#### 3. Optimize Hooks
- Add caching for expensive operations
- Use parallel execution where possible
- Set appropriate timeouts
- Reduce number of command invocations

#### 4. Reduce Context
- Use specific `applyTo` patterns (don't load all instructions)
- Remove unused customizations
- Consolidate duplicate content

---

## Common Error Messages

### "Invalid YAML frontmatter"
**Cause**: Malformed YAML in file header  
**Fix**: Validate YAML syntax, check indentation

### "Tool not found: [tool_name]"
**Cause**: Tool referenced but not available  
**Fix**: Check tool availability, update configuration

### "Maximum context length exceeded"
**Cause**: Too much content in instructions/prompts  
**Fix**: Reduce instruction size, split into multiple files

### "Hook execution timeout"
**Cause**: Command taking too long  
**Fix**: Increase timeout or optimize command

### "MCP server connection failed"
**Cause**: Server not running or misconfigured  
**Fix**: Start server, check configuration, verify logs

---

## Debug Mode

### Enable Debug Logging
```bash
# Set environment variable
export COPILOT_DEBUG=1

# Or in VS Code settings.json
{
  "github.copilot.debug": true,
  "github.copilot.advanced": {
    "debug.logLevel": "debug"
  }
}
```

### Check Logs
```bash
# VS Code output panel
# View → Output → Select "GitHub Copilot"

# Or log file location
# macOS/Linux: ~/.copilot/logs/
# Windows: %APPDATA%\.copilot\logs\
```

---

## Getting Help

### Before Asking
1. Check this troubleshooting guide
2. Review [FAQ](faq.md)
3. Search existing GitHub issues
4. Enable debug mode and collect logs

### Include in Bug Reports
- VS Code version
- Copilot extension version
- Customization file causing issue
- Relevant logs
- Steps to reproduce

---

**← Previous:** [Best Practices](README.md)  
**→ Next:** [FAQ](faq.md)
