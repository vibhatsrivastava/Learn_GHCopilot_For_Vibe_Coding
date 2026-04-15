---
name: 'scaffold-agent'
description: 'Generate AI agent boilerplate with LangChain'
argument-hint: '[agent name] [agent purpose]'
tools: ['createFile', 'editFiles']
---

Generate a complete AI agent implementation for **${input:agentName}** that **${input:agentPurpose:analyzes data}**.

## Requirements

### 1. Agent Class
Create agent in `src/agents/${input:agentName:snake_case}.py`:
- Inherit from Pydantic BaseModel
- Standard configuration fields (name, temperature, model, max_tokens)
- Async `run()` method as main interface
- Internal `_execute()` method for implementation
- Proper error handling and logging
- Type hints throughout

### 2. Agent Configuration
- Use reasonable defaults for temperature (0.3 for factual, 0.7 for creative)
- Support multiple models (GPT-4, Claude)
- Configurable max tokens with validation
- System prompt as class attribute

### 3. Testing
Create tests in `tests/agents/test_${input:agentName:snake_case}.py`:
- Test basic agent execution
- Test error handling
- Mock LLM calls
- Test edge cases (empty input, long input)

### 4. Integration
Update `src/agents/__init__.py` to export the new agent.

## Code Template

### Agent Class
```python
"""${input:agentName} agent implementation."""
from typing import Optional
import structlog
from pydantic import BaseModel, Field
from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

logger = structlog.get_logger()

class ${input:agentName}Agent(BaseModel):
    """
    Agent for ${input:agentPurpose:analyzing data}.
    
    This agent uses LangChain to ${input:agentPurpose}.
    """
    
    name: str = "${input:agentName}"
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    model: str = "gpt-4"
    max_tokens: int = Field(default=4000, gt=0, le=8000)
    
    system_prompt: str = \"\"\"
    You are ${input:agentName}, an AI assistant specialized in ${input:agentPurpose}.
    
    Your role is to:
    - [Add specific responsibilities]
    - [Add capabilities]
    - [Add constraints]
    
    Always provide clear, actionable responses.
    \"\"\"
    
    class Config:
        arbitrary_types_allowed = True
    
    async def run(self, query: str) -> str:
        """
        Execute the agent with the given query.
        
        Args:
            query: User query or task description
            
        Returns:
            Agent response
            
        Raises:
            ValueError: If query is empty
            RuntimeError: If execution fails
        """
        if not query or not query.strip():
            raise ValueError("Query cannot be empty")
        
        logger.info(
            "agent_execution_started",
            agent=self.name,
            model=self.model,
            temperature=self.temperature
        )
        
        try:
            result = await self._execute(query)
            logger.info("agent_execution_completed", agent=self.name)
            return result
        except Exception as e:
            logger.error(
                "agent_execution_failed",
                agent=self.name,
                error=str(e)
            )
            raise RuntimeError(f"Agent execution failed: {e}") from e
    
    async def _execute(self, query: str) -> str:
        """Internal execution logic."""
        llm = ChatOpenAI(
            model=self.model,
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            ("user", "{query}")
        ])
        
        chain = prompt | llm
        response = await chain.ainvoke({"query": query})
        
        return response.content
```

### Tests Template
```python
"""Tests for ${input:agentName} agent."""
import pytest
from unittest.mock import AsyncMock, patch
from src.agents.${input:agentName:snake_case} import ${input:agentName}Agent

@pytest.fixture
def agent():
    """Create agent instance for testing."""
    return ${input:agentName}Agent()

@pytest.mark.asyncio
async def test_agent_run_success(agent):
    """Test successful agent execution."""
    with patch('src.agents.${input:agentName:snake_case}.ChatOpenAI') as mock_llm:
        mock_response = AsyncMock()
        mock_response.content = "Test response"
        mock_llm.return_value.ainvoke = AsyncMock(return_value=mock_response)
        
        result = await agent.run("test query")
        
        assert result == "Test response"
        mock_llm.return_value.ainvoke.assert_called_once()

@pytest.mark.asyncio
async def test_agent_empty_query_raises_error(agent):
    """Test that empty query raises ValueError."""
    with pytest.raises(ValueError, match="Query cannot be empty"):
        await agent.run("")

@pytest.mark.asyncio
async def test_agent_execution_failure(agent):
    """Test error handling on execution failure."""
    with patch('src.agents.${input:agentName:snake_case}.ChatOpenAI') as mock_llm:
        mock_llm.return_value.ainvoke = AsyncMock(side_effect=Exception("API error"))
        
        with pytest.raises(RuntimeError, match="Agent execution failed"):
            await agent.run("test query")
```

### Integration Update
```python
# src/agents/__init__.py
from .${input:agentName:snake_case} import ${input:agentName}Agent

__all__ = [
    "${input:agentName}Agent",
    # ... other agents
]
```

## Usage Example
```python
from src.agents import ${input:agentName}Agent

agent = ${input:agentName}Agent(temperature=0.5, model="gpt-4")
result = await agent.run("Your query here")
print(result)
```

## Final Checklist
- [ ] Agent class with Pydantic validation
- [ ] Async run() and _execute() methods
- [ ] Proper error handling and logging
- [ ] Comprehensive tests with mocking
- [ ] Updated __init__.py for exports
- [ ] Type hints throughout
- [ ] Docstrings for all public methods
