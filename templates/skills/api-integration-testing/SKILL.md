---
name: 'api-integration-testing'
description: 'Multi-step API integration testing with validation and reporting'
argument-hint: '[API base URL] [test suite path]'
user-invocable: true
---

# API Integration Testing Skill

Comprehensive API integration testing workflow with validation, execution, and detailed reporting.

## Workflow Steps

### Step 1: Validate API Configuration
- Check API base URL accessibility
- Verify authentication credentials (if required)
- Test connection with health endpoint
- Validate environment configuration

### Step 2: Load and Validate Test Suite
- Scan test suite directory: `${input:testSuitePath:tests/integration/api/}`
- Load all test files matching pattern `test_*.py`
- Validate test structure and requirements
- Check for required fixtures and dependencies

### Step 3: Execute Test Suite
Use the [test template](test_template.py) pattern:
- Run pytest with proper markers (`-m api_integration`)
- Capture detailed output including:
  - Request/response payloads
  - Response times
  - Status codes
  - Validation failures
- Generate XML and JSON reports

### Step 4: Analyze Results
- Calculate pass/fail statistics
- Identify common failure patterns
- Check performance thresholds
- Highlight critical failures

### Step 5: Generate Report
Create comprehensive report with:
- **Summary**: Total tests, pass/fail counts, duration
- **Failed Tests**: Details with request/response
- **Performance**: Response time analysis
- **Recommendations**: Specific fixes for failures

### Step 6: Cleanup
- Clear temporary test data
- Reset database state (if applicable)
- Archive test artifacts

## Usage

Invoke with API base URL and test suite path:
```
/api-integration-testing https://api.staging.example.com tests/integration/
```

## Test Template Reference

See [test_template.py](test_template.py) for the standard test structure:
- Authentication setup
- Request validation
- Response assertions
- Error handling patterns

## Example Test Suite Structure

```python
# tests/integration/api/test_users.py
import pytest
import requests

@pytest.mark.api_integration
class TestUsersAPI:
    def test_create_user(self, api_base_url, auth_headers):
        """Test user creation endpoint."""
        response = requests.post(
            f"{api_base_url}/users",
            json={"email": "test@example.com", "name": "Test"},
            headers=auth_headers
        )
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "test@example.com"
        assert "id" in data
    
    def test_get_user(self, api_base_url, auth_headers, test_user):
        """Test get user endpoint."""
        response = requests.get(
            f"{api_base_url}/users/{test_user['id']}",
            headers=auth_headers
        )
        assert response.status_code == 200
        assert response.json()["id"] == test_user["id"]
```

## Configuration

### Environment Variables Required
- `API_BASE_URL` - Base URL for API
- `API_KEY` or `AUTH_TOKEN` - Authentication credentials
- `TEST_TIMEOUT` - Request timeout in seconds (default: 30)

### Test Markers
Use pytest markers to categorize tests:
- `@pytest.mark.api_integration` - Integration tests
- `@pytest.mark.smoke` - Critical smoke tests
- `@pytest.mark.slow` - Long-running tests

## Common Failure Patterns and Fixes

### Authentication Failures (401)
- **Check**: API key/token validity
- **Fix**: Refresh authentication token
- **Command**: Update `AUTH_TOKEN` env variable

### Timeout Errors
- **Check**: Network connectivity, API health
- **Fix**: Increase timeout, check API status
- **Command**: Set `TEST_TIMEOUT=60`

### Validation Errors (422)
- **Check**: Request payload structure
- **Fix**: Update Pydantic models to match API
- **Command**: Review API docs for schema changes

### Rate Limiting (429)
- **Check**: Request frequency
- **Fix**: Add delays between requests, use retry logic
- **Command**: Implement exponential backoff

## Report Format

```markdown
# API Integration Test Report

## Summary
- **Total Tests**: 45
- **Passed**: 42
- **Failed**: 3
- **Duration**: 2m 34s
- **Average Response Time**: 245ms

## Failed Tests
### test_create_user_duplicate_email
- **Endpoint**: POST /users
- **Expected**: 409 Conflict
- **Actual**: 500 Internal Server Error
- **Fix**: Check database unique constraint

### test_get_nonexistent_user
- **Endpoint**: GET /users/99999
- **Expected**: 404 Not Found
- **Actual**: 500 Internal Server Error
- **Fix**: Add proper error handling for missing resources

## Performance Analysis
- **Fastest**: test_health_check (12ms)
- **Slowest**: test_bulk_import (4.2s)
- **Above Threshold**: 2 tests exceeded 2s limit

## Recommendations
1. Fix error handling in user endpoints (2 issues)
2. Optimize bulk_import endpoint (performance)
3. Update API documentation for schema changes
```

## Best Practices
- Run integration tests in isolated environment
- Use test data fixtures for repeatability
- Clean up test data after execution
- Monitor API rate limits
- Log all API interactions for debugging
- Use meaningful test names and docstrings

## Example Execution

```bash
# Run all API integration tests
pytest tests/integration/api/ -m api_integration -v

# Run with report generation
pytest tests/integration/api/ \
  --html=reports/integration.html \
  --json-report --json-report-file=reports/integration.json

# Run smoke tests only
pytest tests/integration/api/ -m "api_integration and smoke"
```

## Integration with CI/CD

Add to GitHub Actions workflow:
```yaml
- name: Run API integration tests
  env:
    API_BASE_URL: https://api.staging.example.com
    API_KEY: ${{ secrets.API_KEY }}
  run: |
    pytest tests/integration/api/ \
      -m api_integration \
      --html=reports/integration.html \
      --json-report
```
