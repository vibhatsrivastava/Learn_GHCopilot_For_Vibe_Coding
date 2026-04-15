---
name: 'generate-pytest-suite'
description: 'Generate comprehensive pytest test suite for a module'
argument-hint: '[file path]'
tools: ['readFiles', 'createFile']
---

Generate a comprehensive pytest test suite for **${input:filePath}**.

## Analysis Steps

1. **Read the target file** to understand:
   - All public functions and classes
   - Function signatures and return types
   - Dependencies and external calls
   - Error conditions

2. **Identify test cases**:
   - Happy path scenarios
   - Edge cases (empty input, None, extremes)
   - Error conditions and exceptions
   - Boundary conditions

## Test Structure

Create test file at `tests/test_${input:filePath:basename}` with:

### 1. Imports and Fixtures
```python
import pytest
from unittest.mock import Mock, patch, AsyncMock
from src.module import function_to_test

@pytest.fixture
def sample_data():
    """Provide sample test data."""
    return {"key": "value"}

@pytest.fixture
def mock_dependency(mocker):
    """Mock external dependency."""
    return mocker.patch('src.module.external_service')
```

### 2. Test Classes (Organize by Class/Module)
```python
class TestClassName:
    """Test suite for ClassName."""
    
    def test_method_success(self):
        """Test successful execution of method."""
        # Arrange
        instance = ClassName()
        
        # Act
        result = instance.method()
        
        # Assert
        assert result == expected
```

### 3. Test Pattern: Arrange-Act-Assert
```python
def test_function_name_scenario(fixture_name):
    """Test function_name with specific scenario."""
    # Arrange - Set up test data and mocks
    input_data = {"test": "data"}
    expected_output = "expected"
    
    # Act - Call the function
    result = function_name(input_data)
    
    # Assert - Verify the result
    assert result == expected_output
```

### 4. Test Async Functions
```python
@pytest.mark.asyncio
async def test_async_function():
    """Test async function."""
    result = await async_function()
    assert result is not None
```

### 5. Test Exceptions
```python
def test_function_raises_error_on_invalid_input():
    """Test that function raises ValueError on invalid input."""
    with pytest.raises(ValueError, match="Expected error message"):
        function(invalid_input)
```

### 6. Parametrized Tests
```python
@pytest.mark.parametrize("input,expected", [
    ("valid", True),
    ("invalid", False),
    ("", False),
    (None, False),
])
def test_validation_function(input, expected):
    """Test validation with multiple inputs."""
    assert validate(input) == expected
```

### 7. Mock External Dependencies
```python
def test_function_with_external_call(mocker):
    """Test function that calls external service."""
    mock_api = mocker.patch('src.module.api_client')
    mock_api.get.return_value = {"data": "mocked"}
    
    result = function_that_calls_api()
    
    assert result["data"] == "mocked"
    mock_api.get.assert_called_once()
```

## Coverage Requirements

Generate tests that achieve:
- **>80% code coverage**
- All public functions tested
- All error paths tested
- Common edge cases covered

## Test Documentation

Each test should have a clear docstring:
```python
def test_calculate_discount_applies_percentage():
    """
    Test that calculate_discount correctly applies percentage discount.
    
    Given a price of 100 and discount of 20%, should return 80.
    """
```

## Mocking Patterns

### Mock Database Calls
```python
def test_save_user(mocker):
    """Test user save with mocked database."""
    mock_db = mocker.patch('src.database.Session')
    mock_db.return_value.add = Mock()
    mock_db.return_value.commit = Mock()
    
    save_user(user_data)
    
    mock_db.return_value.add.assert_called_once()
    mock_db.return_value.commit.assert_called_once()
```

### Mock AWS Services (with moto)
```python
from moto import mock_s3
import boto3

@mock_s3
def test_upload_to_s3():
    """Test S3 upload with moto."""
    s3 = boto3.client('s3', region_name='us-east-1')
    s3.create_bucket(Bucket='test-bucket')
    
    upload_file('test.txt', 'test-bucket')
    
    objects = s3.list_objects_v2(Bucket='test-bucket')
    assert len(objects['Contents']) == 1
```

### Mock HTTP Requests
```python
def test_fetch_data_from_api(mocker):
    """Test API data fetching."""
    mock_response = Mock()
    mock_response.json.return_value = {"id": 1, "name": "Test"}
    mock_response.status_code = 200
    
    mocker.patch('requests.get', return_value=mock_response)
    
    result = fetch_data("http://api.example.com")
    
    assert result["id"] == 1
```

## Final Output

Generate a complete test file with:
- [ ] Comprehensive test coverage (>80%)
- [ ] Tests for all public functions
- [ ] Edge cases and error conditions
- [ ] Proper mocking of external dependencies
- [ ] Clear test names and docstrings
- [ ] Fixtures for shared setup
- [ ] Parametrized tests where applicable
- [ ] Async tests if needed

## Example Complete Test File
```python
"""Tests for user_service module."""
import pytest
from unittest.mock import Mock
from src.services.user_service import UserService, UserNotFoundError

@pytest.fixture
def user_service():
    """Create UserService instance."""
    return UserService()

@pytest.fixture
def sample_user():
    """Provide sample user data."""
    return {"email": "test@example.com", "name": "Test User"}

class TestUserService:
    """Test suite for UserService."""
    
    def test_create_user_success(self, user_service, sample_user):
        """Test successful user creation."""
        result = user_service.create_user(sample_user)
        
        assert result.email == sample_user["email"]
        assert result.id is not None
    
    def test_create_user_duplicate_raises_error(self, user_service, sample_user):
        """Test that duplicate email raises ValueError."""
        user_service.create_user(sample_user)
        
        with pytest.raises(ValueError, match="already exists"):
            user_service.create_user(sample_user)
    
    @pytest.mark.parametrize("email", [
        "",
        "invalid-email",
        None,
        "test@",
    ])
    def test_create_user_invalid_email_raises_error(self, user_service, email):
        """Test that invalid email raises ValueError."""
        with pytest.raises(ValueError):
            user_service.create_user({"email": email, "name": "Test"})
```
