# MCP Server Integration

Connect GitHub Copilot to external tools and services through Model Context Protocol (MCP).

> [← Back to Advanced Topics](README.md)

---

## What is MCP?

**Model Context Protocol (MCP)** is a standardized protocol for connecting AI assistants to external data sources and tools. It enables Copilot to:

- Query databases in real-time
- Search the web for current information
- Access file systems and cloud storage
- Interact with APIs and services
- Use custom tools specific to your workflow

## Why Use MCP Servers?

### Without MCP
- Copilot relies only on training data (static, potentially outdated)
- No access to your private data or services
- Limited to code generation without runtime context

### With MCP
- Real-time access to current information
- Query your databases and APIs
- Integrate with your company's tools
- Dynamic context based on actual data

## Installing MCP Servers

### 1. Install MCP CLI

```bash
npm install -g @modelcontextprotocol/cli
```

### 2. Configure Copilot Settings

Edit `~/.copilot/config.json` or workspace `.github/copilot/config.json`:

```json
{
  "mcp": {
    "servers": {
      "filesystem": {
        "command": "mcp-server-filesystem",
        "args": ["--root", "/path/to/project"],
        "description": "File system access"
      },
      "postgres": {
        "command": "mcp-server-postgres",
        "args": ["--connection-string", "${env:DATABASE_URL}"],
        "description": "PostgreSQL database access"
      }
    }
  }
}
```

### 3. Start MCP Servers

```bash
# Start individual server
mcp start filesystem

# Start all configured servers
mcp start --all

# Check server status
mcp status
```

## Popular MCP Servers

### Filesystem Server

Access local files and directories.

```json
{
  "filesystem": {
    "command": "mcp-server-filesystem",
    "args": ["--root", "${workspaceFolder}", "--watch"],
    "tools": ["read_file", "write_file", "list_directory", "search_files"]
  }
}
```

**Use Cases:**
- Search across codebase
- Read configuration files
- Analyze project structure

### Database Servers

Query databases directly from Copilot.

```json
{
  "postgres": {
    "command": "mcp-server-postgres",
    "args": [
      "--connection-string",
      "postgresql://user:pass@localhost:5432/mydb",
      "--read-only"
    ],
    "tools": ["query", "list_tables", "describe_table", "explain_query"]
  }
}
```

**Use Cases:**
- Generate queries based on schema
- Debug database issues
- Validate data transformations

### Web Search Server

Search the web for current information.

```json
{
  "search": {
    "command": "mcp-server-brave-search",
    "args": ["--api-key", "${env:BRAVE_API_KEY}"],
    "tools": ["web_search", "news_search"]
  }
}
```

**Use Cases:**
- Research latest library versions
- Find current best practices
- Check for known issues

### AWS Server

Interact with AWS services.

```json
{
  "aws": {
    "command": "mcp-server-aws",
    "args": [
      "--profile", "default",
      "--region", "us-east-1",
      "--services", "s3,lambda,dynamodb"
    ],
    "tools": ["list_resources", "get_resource", "invoke_lambda"]
  }
}
```

**Use Cases:**
- Check AWS resource configuration
- Debug Lambda functions
- Query DynamoDB tables

## Creating Custom MCP Servers

### Basic Server Structure

```python
# custom_mcp_server.py
from mcp import Server, Tool
from typing import Any, Dict

server = Server("my-custom-server")

@server.tool()
def get_user_data(user_id: str) -> Dict[str, Any]:
    """
    Retrieve user data from internal API.
    
    Args:
        user_id: The user ID to lookup
        
    Returns:
        User data dictionary
    """
    # Your custom logic here
    response = requests.get(f"https://api.internal.com/users/{user_id}")
    return response.json()

@server.tool()
def search_tickets(query: str, status: str = "open") -> list:
    """
    Search Jira tickets.
    
    Args:
        query: Search query string
        status: Ticket status filter (open, closed, all)
        
    Returns:
        List of matching tickets
    """
    # Your Jira API integration
    tickets = jira_client.search_issues(
        f"text ~ '{query}' AND status = '{status}'"
    )
    return [ticket.fields.summary for ticket in tickets]

if __name__ == "__main__":
    server.run()
```

### Registering Custom Server

```json
{
  "mcp": {
    "servers": {
      "internal": {
        "command": "python",
        "args": ["${workspaceFolder}/tools/custom_mcp_server.py"],
        "description": "Internal tools and APIs",
        "env": {
          "API_KEY": "${env:INTERNAL_API_KEY}",
          "JIRA_URL": "${env:JIRA_URL}"
        }
      }
    }
  }
}
```

## Advanced Configuration

### Environment Variables

```json
{
  "mcp": {
    "servers": {
      "production-db": {
        "command": "mcp-server-postgres",
        "args": ["--connection-string", "${env:PROD_DATABASE_URL}"],
        "enabled": "${env:ENVIRONMENT} == 'production'"
      }
    }
  }
}
```

### Conditional Activation

```json
{
  "mcp": {
    "servers": {
      "aws": {
        "command": "mcp-server-aws",
        "enabled": "fileExists('.aws/credentials')",
        "autoStart": false
      }
    }
  }
}
```

### Security & Access Control

```json
{
  "mcp": {
    "servers": {
      "database": {
        "command": "mcp-server-postgres",
        "args": ["--read-only", "--connection-string", "${secret:DB_URL}"],
        "sandbox": {
          "network": "localhost-only",
          "filesystem": "none",
          "env": ["DATABASE_URL"]
        }
      }
    }
  }
}
```

## Using MCP Tools in Prompts

Once MCP servers are running, tools are available in customizations:

```markdown
---
name: 'debug-api-with-db'
description: 'Debug API issues by querying database'
tools:
  - 'postgres.query'
  - 'postgres.explain_query'
---

When debugging API issues:
1. Check database schema: Use `postgres.describe_table`
2. Run diagnostic queries: Use `postgres.query` 
3. Analyze query performance: Use `postgres.explain_query`
```

## Troubleshooting

### Server Won't Start

```bash
# Check server availability
mcp list

# Test server manually
mcp-server-filesystem --root /tmp --test

# Check logs
tail -f ~/.copilot/mcp/logs/filesystem.log
```

### Tool Not Available

1. Verify server is running: `mcp status`
2. Check server configuration in `config.json`
3. Restart Copilot: Reload VS Code window
4. Check server logs for errors

### Performance Issues

```json
{
  "mcp": {
    "servers": {
      "database": {
        "caching": {
          "enabled": true,
          "ttl": 300
        },
        "rateLimit": {
          "maxRequests": 10,
          "window": 60
        }
      }
    }
  }
}
```

## Best Practices

✓ **Start small**: Begin with one or two servers  
✓ **Use read-only**: For databases, enable read-only mode  
✓ **Cache results**: Enable caching for expensive operations  
✓ **Rate limit**: Prevent excessive API calls  
✓ **Monitor usage**: Check logs for errors and performance  
✓ **Secure secrets**: Use environment variables, not hardcoded credentials  
✓ **Document tools**: Provide clear descriptions for each tool

## Security Considerations

- **Never hardcode credentials** in configuration files
- **Use read-only connections** when possible
- **Implement timeouts** to prevent long-running queries
- **Audit tool usage** through logging
- **Restrict network access** using sandboxing
- **Validate inputs** in custom servers
- **Review generated queries** before execution

## Example: Complete Database Integration

```json
{
  "mcp": {
    "servers": {
      "app-database": {
        "command": "mcp-server-postgres",
        "args": [
          "--connection-string", "${env:DATABASE_URL}",
          "--read-only",
          "--timeout", "10000",
          "--max-rows", "100"
        ],
        "description": "Application database (read-only)",
        "tools": [
          "query",
          "list_tables",
          "describe_table",
          "get_indexes",
          "explain_query"
        ],
        "caching": {
          "enabled": true,
          "ttl": 300,
          "patterns": ["SHOW %", "DESCRIBE %"]
        },
        "rateLimit": {
          "maxRequests": 20,
          "window": 60
        },
        "logging": {
          "level": "info",
          "file": "${workspaceFolder}/.logs/mcp-database.log"
        }
      }
    }
  }
}
```

## Resources

- [MCP Specification](https://modelcontextprotocol.io)
- [Available MCP Servers](https://github.com/modelcontextprotocol/servers)
- [Custom Server SDKs](https://github.com/modelcontextprotocol/sdk)
- [VS Code MCP Extension](https://marketplace.visualstudio.com/items?itemName=mcp.mcp-client)

---

**← Previous:** [Advanced Topics](README.md)  
**→ Next:** [Hooks Deep Dive](hooks-deep-dive.md)
