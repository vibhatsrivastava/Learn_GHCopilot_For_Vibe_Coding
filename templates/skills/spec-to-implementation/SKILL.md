---
name: spec-to-implementation
description: "Complete specification-driven development workflow: validate spec → generate OpenAPI → create models → generate tests → implement endpoints → validate. Use when: implementing features from specifications, converting specs to working code, ensuring spec-code alignment."
---

# Spec-to-Implementation Skill

Complete end-to-end workflow for implementing features from specifications using specification-driven development practices.

## Overview

This skill automates the complete journey from specification to tested implementation:

```
Specification → OpenAPI Schema → Models → Tests → Implementation → Validation
```

## Prerequisites

Before running this skill, ensure:

1. ✅ **Specification exists** at `specs/<feature>/spec.md`
2. ✅ **Acceptance criteria defined** with AC1, AC2, etc.
3. ✅ **Technical plan created** at `specs/<feature>/plan.md`
4. ✅ **Database migrations** completed (if required)
5. ✅ **Dependencies installed** as per plan

## Workflow Phases

### Phase 1: Validate Specification

**Objective**: Ensure specification is complete and well-formed

**Steps**:
1. Read `specs/<feature>/spec.md`
2. Verify presence of:
   - Feature description
   - Acceptance criteria (AC1, AC2, ...)
   - Requirements and constraints
   - Success metrics
3. Check for ambiguities or gaps
4. Validate acceptance criteria are testable

**Exit Criteria**: Specification is complete and unambiguous

---

### Phase 2: Generate OpenAPI Specification

**Objective**: Create machine-readable API contract

**Steps**:
1. Read specification requirements
2. Identify API endpoints (CRUD operations)
3. Generate OpenAPI 3.0 schema with:
   - Paths and operations
   - Request/response schemas
   - Validation rules
   - Examples
   - Error responses
4. Save to `specs/<feature>/openapi.yaml`
5. Validate with `swagger-cli validate`

**Output**: `specs/<feature>/openapi.yaml`

**Exit Criteria**: OpenAPI spec passes validation

---

### Phase 3: Generate Data Models

**Objective**: Create type-safe models from OpenAPI schemas

**Python (FastAPI + Pydantic)**:
```python
# Generate: app/models/<feature>.py

from pydantic import BaseModel, Field, HttpUrl
from datetime import datetime
from typing import Optional

class {{ Feature }}Create(BaseModel):
    """
    Schema for creating {{ feature }}.
    
    OpenAPI: specs/<feature>/openapi.yaml#/components/schemas/{{ Feature }}Create
    """
    field1: str = Field(..., min_length=1, max_length=500)
    field2: Optional[int] = Field(None, ge=0)

class {{ Feature }}({{ Feature }}Create):
    """
    Complete {{ feature }} representation.
    
    OpenAPI: specs/<feature>/openapi.yaml#/components/schemas/{{ Feature }}
    """
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
```

**TypeScript**:
```typescript
// Generate: src/models/<feature>.ts

/**
 * Schema for creating {{ feature }}
 * OpenAPI: specs/<feature>/openapi.yaml#/components/schemas/{{ Feature }}Create
 */
export interface {{ Feature }}Create {
  field1: string;  // 1-500 characters
  field2?: number;  // >= 0
}

export interface {{ Feature }} extends {{ Feature }}Create {
  id: number;
  createdAt: Date;
  updatedAt: Date;
}
```

**Output**: 
- Python: `app/models/<feature>.py`
- TypeScript: `src/models/<feature>.ts`

---

### Phase 4: Generate Test Suite

**Objective**: Create comprehensive tests from acceptance criteria

**Steps**:
1. Read acceptance criteria from spec
2. Generate test scaffolds using AAA pattern
3. Create fixtures for test data
4. Include:
   - Happy path tests (1 per AC)
   - Error scenario tests
   - Edge case tests
   - Security tests
   - Performance tests (if specified)
5. Save to `tests/test_<feature>.py`

**Output**: `tests/test_<feature>.py`, `tests/conftest.py`

**Template**:
```python
@pytest.mark.asyncio
async def test_ac1_{{ description }}(client, sample_data):
    """
    AC1: {{ full acceptance criteria text }}
    
    Spec: specs/<feature>/spec.md#AC1
    """
    # Arrange
    payload = sample_data
    
    # Act
    response = await client.post("/<endpoint>", json=payload)
    
    # Assert
    assert response.status_code == 201
    assert response.json()["field1"] == payload["field1"]
```

**Exit Criteria**: All acceptance criteria have corresponding tests

---

### Phase 5: Implement API Endpoints

**Objective**: Create working implementation that passes tests

**Python (FastAPI)**:
```python
# Generate: app/routes/<feature>.py

from fastapi import APIRouter, HTTPException, Depends, status
from app.models.<feature> import {{ Feature }}, {{ Feature }}Create
from app.services.<feature> import {{ Feature }}Service

router = APIRouter(prefix="/<resource>", tags=["<feature>"])

@router.post("/", status_code=status.HTTP_201_CREATED, response_model={{ Feature }})
async def create_{{ resource }}(
    data: {{ Feature }}Create,
    service: {{ Feature }}Service = Depends()
) -> {{ Feature }}:
    """
    Create a new {{ resource }}.
    
    OpenAPI: specs/<feature>/openapi.yaml#/paths/~1<resource>/post
    Acceptance Criteria: AC1-AC6 from specs/<feature>/spec.md
    
    Args:
        data: {{ Resource }} creation data
        service: Injected service
    
    Returns:
        Created {{ resource }}
    
    Raises:
        HTTPException 400: Invalid input
        HTTPException 409: Duplicate resource
    """
    try:
        return await service.create(data)
    except DuplicateError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
```

**Service Layer**:
```python
# Generate: app/services/<feature>.py

from app.models.<feature> import {{ Feature }}, {{ Feature }}Create
from app.repositories.<feature> import {{ Feature }}Repository

class {{ Feature }}Service:
    def __init__(self, repository: {{ Feature }}Repository):
        self.repository = repository
    
    async def create(self, data: {{ Feature }}Create) -> {{ Feature }}:
        """Create new {{ resource }}."""
        # Business logic validation
        # ...
        
        # Create via repository
        return await self.repository.create(data)
```

**Repository Layer**:
```python
# Generate: app/repositories/<feature>.py

from sqlalchemy.orm import Session
from app.models.<feature> import {{ Feature }}, {{ Feature }}Create
from app.database.models import {{ Feature }}Model

class {{ Feature }}Repository:
    def __init__(self, db: Session):
        self.db = db
    
    async def create(self, data: {{ Feature }}Create) -> {{ Feature }}:
        """Persist {{ resource }} to database."""
        db_obj = {{ Feature }}Model(**data.dict())
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return {{ Feature }}.from_orm(db_obj)
```

**Output**: 
- `app/routes/<feature>.py`
- `app/services/<feature>.py`
- `app/repositories/<feature>.py`

---

### Phase 6: Run Tests

**Objective**: Verify implementation meets specification

**Steps**:
1. Run test suite: `pytest tests/test_<feature>.py -v`
2. Check code coverage: `pytest --cov=app.<feature>`
3. Verify all acceptance criteria pass
4. Fix any failing tests
5. Ensure coverage >= 80%

**Exit Criteria**: 
- ✅ All tests pass
- ✅ Coverage >= 80%
- ✅ No warnings or errors

---

### Phase 7: Validate Against Specification

**Objective**: Ensure implementation aligns with spec

**Validation Checklist**:
- [ ] All acceptance criteria implemented
- [ ] All API endpoints match OpenAPI spec
- [ ] Request/response validation works
- [ ] Error handling matches spec
- [ ] Security requirements met
- [ ] Performance requirements met (if specified)
- [ ] Documentation complete

**Steps**:
1. Compare implemented endpoints vs. OpenAPI spec
2. Verify all acceptance criteria have corresponding code
3. Check for spec drift (code not in spec)
4. Run integration tests
5. Generate API documentation

---

### Phase 8: Update Documentation

**Objective**: Keep documentation synchronized with code

**Generate**:
1. **API Documentation** from OpenAPI spec:
   ```bash
   npx @redocly/cli build-docs specs/<feature>/openapi.yaml -o docs/<feature>.html
   ```

2. **Code Documentation**:
   - Add module docstrings
   - Document public API functions
   - Include usage examples

3. **Changelog Entry**:
   ```markdown
   ## [Version] - Date
   
   ### Added
   - **{{ Feature }}** (Spec: specs/<feature>/spec.md)
     - Endpoint 1: Description
     - Endpoint 2: Description
     - Acceptance criteria: AC1-AC6 validated
   ```

4. **README Update**:
   - Add feature to features list
   - Update usage examples
   - Link to API documentation

---

## Usage

### Run Complete Workflow

```bash
# Using the skill
/spec-to-implementation feature=bookmarks
```

### Step-by-Step Execution

```python
# Run skill script
python .github/skills/spec-to-implementation/execute.py --feature bookmarks

# Or run phases individually
python execute.py --feature bookmarks --phase validate-spec
python execute.py --feature bookmarks --phase generate-openapi
python execute.py --feature bookmarks --phase generate-models
python execute.py --feature bookmarks --phase generate-tests
python execute.py --feature bookmarks --phase implement
python execute.py --feature bookmarks --phase run-tests
python execute.py --feature bookmarks --phase validate
python execute.py --feature bookmarks --phase documentation
```

---

## Example Execution

### Input: Specification

```markdown
# Bookmark Manager API Specification

## Feature
Users can save and organize bookmarks with tags.

## Acceptance Criteria
- AC1: Users can create bookmarks with URL, title, tags
- AC2: Duplicate URLs return 409 Conflict
- AC3: Invalid URLs return 400 Bad Request
- AC4: Users can retrieve their bookmarks with pagination
- AC5: Users can search bookmarks by tags
- AC6: Users can delete their bookmarks
```

### Output: Working Implementation

After running the skill:

1. ✅ `specs/bookmarks/openapi.yaml` created
2. ✅ `app/models/bookmarks.py` with Pydantic models
3. ✅ `tests/test_bookmarks.py` with 12 test functions
4. ✅ `app/routes/bookmarks.py` with API endpoints
5. ✅ `app/services/bookmarks.py` with business logic
6. ✅ `app/repositories/bookmarks.py` with data access
7. ✅ All tests passing (100% AC coverage)
8. ✅ Code coverage: 87%
9. ✅ API documentation generated

---

## Quality Gates

This skill enforces:

- ✅ **Specification Completeness**: All AC defined
- ✅ **OpenAPI Validation**: Spec passes `swagger-cli validate`
- ✅ **Type Safety**: Models generated from schemas
- ✅ **Test Coverage**: >= 80% code coverage
- ✅ **AC Coverage**: 100% of AC have tests
- ✅ **Spec Alignment**: Implementation matches OpenAPI
- ✅ **Documentation**: API docs auto-generated

---

## Configuration

Create `.spec-to-implementation.config.json`:

```json
{
  "language": "python",
  "framework": "fastapi",
  "database": "postgresql",
  "testFramework": "pytest",
  "minCoverage": 80,
  "strictMode": true,
  "autoValidate": true,
  "generateDocs": true
}
```

---

## Related Documentation

- [Spec-Driven Development Guide](../../docs/getting-started/spec-driven-development.md)
- [Spec-First API Instructions](../instructions/spec-first-api-design.instructions.md)
- [Generate OpenAPI Spec Prompt](../prompts/generate-openapi-spec.prompt.md)
- [Generate Tests from Spec Prompt](../prompts/generate-tests-from-spec.prompt.md)

---

## Troubleshooting

### Issue: OpenAPI Validation Fails

**Solution**: Check for:
- Missing required fields
- Invalid schema references
- Incorrect YAML syntax

### Issue: Tests Failing

**Solution**:
- Re-read acceptance criteria
- Check test assertions match expected behavior
- Verify test data fixtures are correct

### Issue: Spec-Code Drift Detected

**Solution**:
- Update OpenAPI spec if requirements changed
- Remove undocumented endpoints
- Ensure all endpoints are in spec

---

**Remember**: Specifications are executable. This skill bridges the gap between documentation and implementation, ensuring they never drift apart.
