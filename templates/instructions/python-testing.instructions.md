---
name: 'Python Testing Standards'
description: 'pytest and unit testing conventions'
applyTo: '**/test_*.py'
---

# Python Testing Standards

## Framework
- **pytest** for all tests
- **pytest-asyncio** for async tests
- **pytest-mock** for mocking
- **moto** for AWS service mocking
- **coverage** for code coverage tracking

## Test Structure

### File Organization
```
tests/
├── unit/               # Unit tests (fast, isolated)
├── integration/        # Integration tests (real dependencies)
├── e2e/               # End-to-end tests
├── fixtures/          # Shared fixtures
└── conftest.py        # pytest configuration
```

### Naming Conventions
- Test files: `test_{module_name}.py`
- Test functions: `test_{function_name}_{scenario}()`
- Test classes: `Test{ClassName}`

## Test Patterns

### Basic Test Structure
```python
import pytest
from myapp.service import UserService

class TestUserService:
    """Test suite for UserService."""
    
    @pytest.fixture
    def service(self):
        """Create service instance for tests."""
        return UserService()
    
    def test_create_user_success(self, service):
        """Test successful user creation."""
        # Arrange
        user_data = {"email": "test@example.com", "name": "Test User"}
        
        # Act
        result = service.create_user(user_data)
        
        # Assert
        assert result.email == "test@example.com"
        assert result.id is not None
    
    def test_create_user_duplicate_email_raises_error(self, service):
        """Test that duplicate email raises ValueError."""
        user_data = {"email": "test@example.com"}
        service.create_user(user_data)
        
        with pytest.raises(ValueError, match="Email already exists"):
            service.create_user(user_data)
```

### Async Tests
```python
import pytest

@pytest.mark.asyncio
async def test_async_function():
    """Test async function."""
    result = await async_operation()
    assert result == expected
```

### Mocking
```python
from unittest.mock import Mock, patch

def test_with_mock(mocker):
    """Test using pytest-mock."""
    mock_client = mocker.patch('myapp.client.APIClient')
    mock_client.return_value.get_data.return_value = {"id": 1}
    
    result = my_function()
    assert result["id"] == 1
    mock_client.return_value.get_data.assert_called_once()
```

### AWS Mocking (moto)
```python
import boto3
from moto import mock_s3

@mock_s3
def test_s3_upload():
    """Test S3 upload with moto."""
    s3 = boto3.client('s3', region_name='us-east-1')
    s3.create_bucket(Bucket='test-bucket')
    
    # Test S3 operations
    s3.put_object(Bucket='test-bucket', Key='test.txt', Body=b'data')
    result = s3.get_object(Bucket='test-bucket', Key='test.txt')
    
    assert result['Body'].read() == b'data'
```

## Fixtures

### Shared Fixtures (conftest.py)
```python
import pytest

@pytest.fixture
def db_session():
    """Provide database session for tests."""
    session = create_test_session()
    yield session
    session.rollback()
    session.close()

@pytest.fixture
def test_user(db_session):
    """Create test user."""
    user = User(email="test@example.com")
    db_session.add(user)
    db_session.commit()
    return user
```

## Coverage Requirements
- Target: **>80%** coverage
- Run: `pytest --cov=src --cov-report=html`
- Exclude: migrations, conftest.py, __init__.py

## Parametrized Tests
```python
@pytest.mark.parametrize("input,expected", [
    ("test@example.com", True),
    ("invalid-email", False),
    ("", False),
])
def test_validate_email(input, expected):
    """Test email validation with multiple inputs."""
    assert validate_email(input) == expected
```

## Test Markers
```python
# Mark slow tests
@pytest.mark.slow
def test_long_running_operation():
    pass

# Mark integration tests
@pytest.mark.integration
def test_database_integration():
    pass

# Run only unit tests: pytest -m "not slow and not integration"
```

## Best Practices
- ✅ Test one thing per test
- ✅ Use descriptive test names
- ✅ Follow Arrange-Act-Assert pattern
- ✅ Use fixtures for setup
- ✅ Mock external dependencies
- ✅ Test edge cases and errors
- ✅ Keep tests fast (<1s per test ideally)
- ❌ Don't test implementation details
- ❌ Don't rely on test execution order
