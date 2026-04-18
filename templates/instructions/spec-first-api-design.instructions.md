---
description: "Specification-first API design standards with OpenAPI, contract validation, and acceptance criteria mapping. Use when: building APIs, designing endpoints, validating contracts, ensuring spec-code alignment."
applyTo: "**/*.{py,ts,js,yaml,yml}"
---

# Specification-First API Design Standards

This instruction enforces specification-driven development practices for API projects, ensuring specifications are executable and synchronized with code.

## Core Principles

### 1. Specification Before Implementation

**Always define the API contract before writing code:**

```yaml
# specs/<feature>/openapi.yaml
openapi: 3.0.0
info:
  title: Bookmark Manager API
  version: 1.0.0
paths:
  /bookmarks:
    post:
      summary: Create a new bookmark
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/BookmarkCreate'
      responses:
        '201':
          description: Bookmark created successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Bookmark'
```

### 2. Acceptance Criteria in Specifications

**Every specification must include testable acceptance criteria:**

```markdown
## Feature: Create Bookmark

### Acceptance Criteria
- AC1: Valid bookmark creation returns 201 with bookmark object
- AC2: Duplicate URLs are rejected with 409 Conflict
- AC3: Invalid URLs return 400 Bad Request with validation errors
- AC4: Missing required fields return 400 with specific field errors
- AC5: Created bookmarks include auto-generated ID and timestamp
- AC6: User can only create bookmarks in their own account
```

### 3. Schema-Driven Code Generation

**Generate Pydantic models, TypeScript interfaces, or other types from OpenAPI schemas:**

Python (FastAPI + Pydantic):
```python
from pydantic import BaseModel, HttpUrl, Field
from datetime import datetime

class BookmarkCreate(BaseModel):
    """Schema for creating a bookmark.
    
    Generated from OpenAPI spec: specs/bookmarks/openapi.yaml#BookmarkCreate
    """
    url: HttpUrl = Field(..., description="Valid HTTP(S) URL")
    title: str = Field(..., min_length=1, max_length=500)
    tags: list[str] = Field(default_factory=list, max_items=20)
    notes: str | None = Field(None, max_length=5000)

class Bookmark(BookmarkCreate):
    """Complete bookmark representation.
    
    Generated from OpenAPI spec: specs/bookmarks/openapi.yaml#Bookmark
    """
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
```

## Implementation Requirements

### API Endpoint Documentation

**Always reference the OpenAPI spec in endpoint docstrings:**

```python
from fastapi import APIRouter, HTTPException, Depends
from app.models import Bookmark, BookmarkCreate
from app.services import BookmarkService

router = APIRouter(prefix="/bookmarks", tags=["bookmarks"])

@router.post("/", status_code=201, response_model=Bookmark)
async def create_bookmark(
    bookmark: BookmarkCreate,
    service: BookmarkService = Depends()
) -> Bookmark:
    """
    Create a new bookmark.
    
    OpenAPI Spec: specs/bookmarks/openapi.yaml#/paths/~1bookmarks/post
    Acceptance Criteria: AC1-AC6 from specs/bookmarks/spec.md
    
    Args:
        bookmark: Bookmark creation data
        service: Injected bookmark service
    
    Returns:
        Created bookmark with ID and timestamps
    
    Raises:
        HTTPException 400: Invalid input data
        HTTPException 409: Duplicate URL
    """
    try:
        return await service.create(bookmark)
    except DuplicateError:
        raise HTTPException(status_code=409, detail="Bookmark URL already exists")
```

### Test Coverage from Acceptance Criteria

**Map each acceptance criteria to test functions:**

```python
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_ac1_valid_bookmark_creation_returns_201():
    """
    AC1: Valid bookmark creation returns 201 with bookmark object.
    
    Spec Reference: specs/bookmarks/spec.md#AC1
    """
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Arrange
        payload = {
            "url": "https://example.com/article",
            "title": "Great Article",
            "tags": ["tech", "ai"]
        }
        
        # Act
        response = await client.post("/bookmarks", json=payload)
        
        # Assert
        assert response.status_code == 201
        data = response.json()
        assert data["url"] == payload["url"]
        assert "id" in data
```

## Best Practices Summary

✅ **DO**:
- Write OpenAPI spec before any code
- Include acceptance criteria in specifications
- Generate code from schemas (don't hand-write)
- Reference specs in code comments and docstrings
- Validate requests/responses against spec
- Map acceptance criteria to test functions
- Version specs with semantic versioning
- Update specs when requirements change

❌ **DON'T**:
- Write code first, then "document" it
- Skip acceptance criteria
- Hand-write schemas that duplicate the spec
- Ignore spec validation failures
- Leave spec and code out of sync
- Change APIs without updating specs

## Related Documentation

- [Spec-Driven Development Guide](../../docs/getting-started/spec-driven-development.md)
- [TDD Integration](../../docs/scenarios/sdd-tdd-integration.md)
- [API Testing Skill](../skills/api-integration-testing/)
