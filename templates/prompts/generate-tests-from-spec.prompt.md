---
description: "Generate comprehensive test suite from specification acceptance criteria with complete AAA pattern coverage"
---

# Generate Tests from Specification

Generate a complete, production-ready test suite based on the specification file.

## Specification Location

`specs/{{ feature_name }}/spec.md`

## Requirements

Create comprehensive tests that:

### 1. Map Acceptance Criteria to Tests

For each acceptance criteria (AC) in the specification:
- Create at least one test function
- Name test clearly: `test_ac{number}_{description}`
- Include AC reference in docstring
- Use AAA pattern (Arrange-Act-Assert)

### 2. Test Coverage

Include tests for:
- ✅ Happy path scenarios (successful operations)
- ✅ Error scenarios (validation failures, conflicts, not found)
- ✅ Edge cases (boundary values, empty inputs, large datasets)
- ✅ Security cases (unauthorized access, permission checks)
- ✅ Performance cases (if specified in AC)

### 3. Test Organization

```
tests/
├── conftest.py           # Shared fixtures
├── test_{{ feature }}.py # Main test file
└── fixtures/             # Test data
    └── {{ feature }}.json
```

## Template Structure

```python
"""
Test suite for {{ Feature Name }}

Specification: specs/{{ feature_name }}/spec.md
OpenAPI Spec: specs/{{ feature_name }}/openapi.yaml

This test suite validates all acceptance criteria from the specification.
"""

import pytest
from httpx import AsyncClient
from app.main import app
from app.models import {{ Model }}
from app.database import get_db

# ==================== FIXTURES ====================

@pytest.fixture
async def client():
    """Async HTTP client for API testing."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
async def db_session():
    """Database session for test isolation."""
    # Setup: Create test database
    db = SessionLocal()
    try:
        yield db
    finally:
        # Teardown: Rollback and close
        db.rollback()
        db.close()


@pytest.fixture
def sample_{{ resource }}():
    """Sample {{ resource }} for testing."""
    return {
        "{{ field }}": "{{ example_value }}",
        "{{ field2 }}": "{{ example_value2 }}"
    }


@pytest.fixture
async def created_{{ resource }}(client, sample_{{ resource }}):
    """Create a {{ resource }} and return it."""
    response = await client.post("/{{ endpoint }}", json=sample_{{ resource }})
    assert response.status_code == 201
    return response.json()


# ==================== ACCEPTANCE CRITERIA TESTS ====================

@pytest.mark.asyncio
async def test_ac1_{{ description }}(client, sample_{{ resource }}):
    """
    AC1: {{ Full acceptance criteria text }}
    
    Spec Reference: specs/{{ feature_name }}/spec.md#AC1
    OpenAPI: specs/{{ feature_name }}/openapi.yaml#/paths/~1{{ endpoint }}/post
    """
    # Arrange
    payload = sample_{{ resource }}
    
    # Act
    response = await client.post("/{{ endpoint }}", json=payload)
    
    # Assert
    assert response.status_code == 201
    data = response.json()
    assert data["{{ field }}"] == payload["{{ field }}"]
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_ac2_{{ description }}(client):
    """
    AC2: {{ Full acceptance criteria text }}
    
    Spec Reference: specs/{{ feature_name }}/spec.md#AC2
    """
    # Arrange
    # ... setup for error scenario
    
    # Act
    response = await client.post("/{{ endpoint }}", json={})
    
    # Assert
    assert response.status_code == 400
    errors = response.json()["detail"]
    assert any("{{ field }}" in str(error) for error in errors)


@pytest.mark.asyncio
@pytest.mark.parametrize("invalid_input,expected_error", [
    ("", "Field cannot be empty"),
    ("x" * 1001, "Field too long"),
    ("invalid@@@", "Invalid format"),
])
async def test_ac3_{{ description }}_with_invalid_input(
    client, 
    invalid_input: str, 
    expected_error: str
):
    """
    AC3: {{ Full acceptance criteria text }}
    
    Spec Reference: specs/{{ feature_name }}/spec.md#AC3
    
    Tests multiple invalid input scenarios using parametrization.
    """
    # Arrange
    payload = {"{{ field }}": invalid_input}
    
    # Act
    response = await client.post("/{{ endpoint }}", json=payload)
    
    # Assert
    assert response.status_code == 400
    assert expected_error in response.json()["detail"]


@pytest.mark.asyncio
async def test_ac4_{{ description }}(client, created_{{ resource }}):
    """
    AC4: {{ Full acceptance criteria text }}
    
    Spec Reference: specs/{{ feature_name }}/spec.md#AC4
    """
    # Arrange
    {{ resource }}_id = created_{{ resource }}["id"]
    
    # Act
    response = await client.get(f"/{{ endpoint }}/{{{ resource }}_id}")
    
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == {{ resource }}_id


# ==================== EDGE CASE TESTS ====================

@pytest.mark.asyncio
async def test_edge_case_{{ description }}(client):
    """
    Test edge case: {{ description }}
    
    Not explicitly in AC but important for robustness.
    """
    # Arrange
    # ... edge case setup
    
    # Act
    response = await client.{{ method }}("/{{ endpoint }}")
    
    # Assert
    assert response.status_code == {{ expected_status }}


# ==================== SECURITY TESTS ====================

@pytest.mark.asyncio
async def test_security_unauthorized_access(client):
    """
    Verify unauthorized users cannot access protected endpoints.
    
    Security Requirement: All endpoints require authentication
    """
    # Act (no authentication header)
    response = await client.get("/{{ endpoint }}")
    
    # Assert
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_security_forbidden_access(client, other_user_token):
    """
    Verify users cannot access resources they don't own.
    
    Security Requirement: Resource ownership enforcement
    """
    # Arrange
    headers = {"Authorization": f"Bearer {other_user_token}"}
    
    # Act
    response = await client.get("/{{ endpoint }}/{{ resource_id }}", headers=headers)
    
    # Assert
    assert response.status_code == 403


# ==================== PERFORMANCE TESTS ====================

@pytest.mark.asyncio
@pytest.mark.performance
async def test_performance_response_time(client):
    """
    Verify API response time meets SLA.
    
    Performance Requirement: {{ requirement }}
    """
    import time
    
    # Arrange
    start_time = time.time()
    
    # Act
    response = await client.get("/{{ endpoint }}")
    
    # Assert
    elapsed_time = (time.time() - start_time) * 1000  # Convert to ms
    assert response.status_code == 200
    assert elapsed_time < {{ max_response_time_ms }}, f"Response took {elapsed_time}ms"


# ==================== INTEGRATION TESTS ====================

@pytest.mark.asyncio
@pytest.mark.integration
async def test_integration_{{ description }}(client):
    """
    Integration test: {{ description }}
    
    Tests the complete workflow across multiple endpoints.
    """
    # Step 1: Create resource
    create_response = await client.post("/{{ endpoint }}", json={...})
    assert create_response.status_code == 201
    {{ resource }}_id = create_response.json()["id"]
    
    # Step 2: Retrieve resource
    get_response = await client.get(f"/{{ endpoint }}/{{{ resource }}_id}")
    assert get_response.status_code == 200
    
    # Step 3: Update resource
    update_response = await client.patch(
        f"/{{ endpoint }}/{{{ resource }}_id}", 
        json={...}
    )
    assert update_response.status_code == 200
    
    # Step 4: Delete resource
    delete_response = await client.delete(f"/{{ endpoint }}/{{{ resource }}_id}")
    assert delete_response.status_code == 204
    
    # Step 5: Verify deletion
    get_deleted_response = await client.get(f"/{{ endpoint }}/{{{ resource }}_id}")
    assert get_deleted_response.status_code == 404
```

## Coverage Requirements

Generated test suite must achieve:
- ✅ 100% of acceptance criteria covered
- ✅ All API endpoints tested (GET, POST, PUT, DELETE, PATCH)
- ✅ All error responses tested (400, 401, 403, 404, 409, 500)
- ✅ Edge cases identified and tested
- ✅ Security requirements validated
- ✅ Performance requirements validated (if specified)

## Output Files

Create:
1. `tests/test_{{ feature_name }}.py` - Main test file
2. `tests/conftest.py` - Shared fixtures (if doesn't exist)
3. `tests/fixtures/{{ feature_name }}.json` - Test data fixtures

## Validation

Run tests with:
```bash
pytest tests/test_{{ feature_name }}.py -v --cov=app.{{ module }}
```

Ensure:
- All tests pass ✅
- Code coverage >= 80% ✅
- No test warnings ✅
