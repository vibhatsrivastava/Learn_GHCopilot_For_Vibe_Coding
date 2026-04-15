---
name: 'Python AI Agent Standards'
description: 'Coding standards and patterns for AI agent development with Python'
applyTo: '**/*.py'
---

# Python AI Agent Development Standards

## Tech Stack
- Python 3.11+
- LangChain / LlamaIndex for orchestration
- Pydantic for data validation
- AsyncIO for concurrent operations

## Code Style
- Black formatter (line length: 100)
- isort for imports
- Type hints required for all functions
- Google-style docstrings

## Agent Patterns

### Agent Class Structure
```python
from pydantic import BaseModel, Field
from langchain.agents import AgentExecutor

class Agent(BaseModel):
    """Base agent class with standard interface."""
    
    name: str
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    model: str = "gpt-4"
    max_tokens: int = Field(default=4000, gt=0)
    
    async def run(self, query: str) -> str:
        """Execute agent with error handling and logging."""
        try:
            result = await self._execute(query)
            return result
        except Exception as e:
            logger.error(f"Agent {self.name} failed: {e}")
            raise
    
    async def _execute(self, query: str) -> str:
        """Internal execution logic."""
        raise NotImplementedError
```

### Prompt Engineering
- Store prompts as separate templates (not hardcoded)
- Use Jinja2 or f-strings for variable substitution
- Version prompts for reproducibility
- Test prompts thoroughly before deploying

### Error Handling
- Implement retry logic with exponential backoff
- Handle rate limiting gracefully
- Log all LLM API calls for debugging
- Use structured exceptions

### Testing
- Mock LLM calls in unit tests (use pytest-mock)
- Integration tests with real API (conditional)
- Test edge cases (empty input, long input, malformed responses)
- Coverage target: >80%

## LLM Best Practices
- Always set temperature explicitly
- Use streaming for long responses (better UX)
- Implement token counting to avoid limits
- Cache expensive calls when appropriate
- Monitor costs and usage

## Logging
```python
import structlog

logger = structlog.get_logger()

# Log all LLM interactions
logger.info("agent_call", agent=agent.name, query=query, model=model)
```

## Configuration
- Use Pydantic Settings for config management
- Environment-based configuration (dev/staging/prod)
- Never commit API keys (use environment variables)
- Use .env files for local development

## Performance
- Use async/await for I/O operations
- Batch requests when possible
- Implement caching layer for repeated queries
- Monitor latency and optimize hot paths

## Example Agent Implementation
```python
from typing import Optional
import openai
from pydantic import BaseModel, Field

class DataAnalyzerAgent(BaseModel):
    """Agent for analyzing data and generating insights."""
    
    name: str = "DataAnalyzer"
    temperature: float = 0.3  # Lower for factual analysis
    model: str = "gpt-4"
    system_prompt: str = "You are a data analysis expert..."
    
    async def analyze(self, data: dict, question: str) -> str:
        """Analyze data and answer question."""
        formatted_data = self._format_data(data)
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": f"Data: {formatted_data}\\n\\nQuestion: {question}"}
        ]
        
        response = await openai.ChatCompletion.acreate(
            model=self.model,
            messages=messages,
            temperature=self.temperature
        )
        
        return response.choices[0].message.content
```
