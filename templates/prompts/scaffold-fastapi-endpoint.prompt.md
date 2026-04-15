---
name: 'scaffold-fastapi-endpoint'
description: 'Generate FastAPI REST endpoint with validation and tests'
argument-hint: '[resource name] [HTTP method]'
tools: ['editFiles', 'readFiles', 'createFile']
---

Generate a complete FastAPI endpoint for **${input:resource}** using **${input:httpMethod:POST}** method.

## Requirements

### 1. Pydantic Models
Create request and response models in `src/api/schemas.py`:
- `${input:resource}Create` - Request model with validation
- `${input:resource}Response` - Response model with all fields
- Use proper type hints (`str`, `int`, `Optional`, etc.)
- Add Field validators (min_length, ge, le, etc.)

### 2. Router Endpoint
Create or update router in `src/api/routers/${input:resource}.py`:
- Use `APIRouter` with prefix `/${input:resource}` and tags
- Implement endpoint with proper HTTP method
- Add dependency injection for database session
- Include comprehensive docstring
- Proper error handling with HTTPException
- Return appropriate status code (201 for POST, 200 for GET, etc.)

### 3. Database Model (if needed)
If creating a new resource, add SQLAlchemy model in `src/models/${input:resource}.py`:
- Inherit from Base
- Add all required columns with types
- Include timestamps (created_at, updated_at)
- Add relationships if needed

### 4. Unit Tests
Create tests in `tests/api/test_${input:resource}.py`:
- Test successful creation/retrieval
- Test validation errors (400)
- Test not found cases (404)
- Test duplicate cases if applicable (409)
- Use TestClient and proper fixtures

## Code Structure

### Pydantic Models Template
```python
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

class ${input:resource}Create(BaseModel):
    """Request model for creating ${input:resource}."""
    # Add fields here with validation
    name: str = Field(..., min_length=1, max_length=100)
    
class ${input:resource}Response(BaseModel):
    """Response model for ${input:resource}."""
    id: int
    name: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
```

### Router Template
```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.api.schemas import ${input:resource}Create, ${input:resource}Response
from src.database import get_db
from src.models.${input:resource} import ${input:resource}

router = APIRouter(
    prefix="/${input:resource}",
    tags=["${input:resource}"],
)

@router.${input:httpMethod:post}(
    "/",
    response_model=${input:resource}Response,
    status_code=status.HTTP_201_CREATED,
    summary="Create ${input:resource}",
)
async def create_${input:resource}(
    data: ${input:resource}Create,
    db: Session = Depends(get_db),
) -> ${input:resource}Response:
    """
    Create a new ${input:resource}.
    
    Args:
        data: ${input:resource} creation data
        db: Database session
        
    Returns:
        Created ${input:resource}
    """
    # Implementation here
    pass
```

## OpenAPI Documentation
- Add proper `summary` and `description` to endpoint decorator
- Include example request/response in docstring
- Document possible error responses (400, 404, 409, 500)

## Final Checklist
- [ ] Pydantic models with validation
- [ ] Router endpoint with error handling
- [ ] Database model (if new resource)
- [ ] Unit tests with good coverage
- [ ] OpenAPI documentation
- [ ] Type hints everywhere
- [ ] Proper HTTP status codes
