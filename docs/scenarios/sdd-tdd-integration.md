# Combining Spec-Driven and Test-Driven Development

> **Maximize quality and speed by integrating specification-first design with test-first implementation**

[Home](../../README.md) > [Scenarios](README.md) > SDD + TDD Integration

---

## 🎯 Why Combine SDD and TDD?

Spec-Driven Development (SDD) and Test-Driven Development (TDD) are **highly complementary methodologies**. When combined, they create a powerful workflow that ensures:

- ✅ **Clear Requirements** — Specifications define what to build
- ✅ **Executable Validation** — Tests verify the implementation
- ✅ **Living Documentation** — Specs and tests evolve together
- ✅ **AI Guardrails** — Specs guide AI code generation, tests validate it
- ✅ **Fast Feedback** — Catch misunderstandings early
- ✅ **Confident Refactoring** — Tests enable safe code improvements

### The Synergy

| SDD Provides | TDD Provides | Result |
|-------------|--------------|--------|
| What to build (requirements) | How to verify (tests) | Clear success criteria |
| Acceptance criteria | Test scaffolds | Automated validation |
| OpenAPI schemas | Contract tests | API compliance |
| Executable specifications | Red-Green-Refactor cycle | Incremental delivery |
| Multi-variant exploration | Test reusability | Risk-free experimentation |

---

## 🔄 The Combined Workflow

```mermaid
graph TD
    A[1. Write Specification] --> B[2. Define Acceptance Criteria]
    B --> C[3. Generate Test Scaffolds]
    C --> D[4. Write Failing Tests - RED]
    D --> E[5. Implement Minimal Code - GREEN]
    E --> F[6. Refactor - REFACTOR]
    F --> G{All AC Met?}
    G -->|No| D
    G -->|Yes| H[7. Validate Against Spec]
    H --> I{Spec Drift?}
    I -->|Yes| J[Update Spec]
    I -->|No| K[Done]
    J --> B
```

### Phase-by-Phase Integration

---

## 📋 Phase 1: Specification with Testable Criteria

**Objective**: Create clear, testable acceptance criteria in your specification

### SDD Activity: Write Specification

Use `/speckit.specify` to create your specification with **testable acceptance criteria**:

```markdown
# User Authentication API

## Feature Description
Secure user registration and authentication system with JWT tokens.

## Acceptance Criteria

### AC1: User Registration
- **Given** a new user provides valid email and password
- **When** they submit registration
- **Then** account is created with hashed password
- **And** user receives confirmation

### AC2: Password Security
- **Given** a user registers
- **When** password is stored
- **Then** password is hashed using bcrypt (cost factor 12)
- **And** plaintext password is never stored

### AC3: Successful Login
- **Given** a registered user with valid credentials
- **When** they attempt login
- **Then** they receive a JWT token
- **And** token is valid for 24 hours
- **And** token contains user ID and role

### AC4: Failed Login Attempts
- **Given** a user provides invalid credentials
- **When** they attempt login
- **Then** they receive 401 Unauthorized
- **And** error message does not reveal which field is incorrect
- **And** failed attempts are logged

### AC5: Token Validation
- **Given** a user has a valid JWT token
- **When** they access protected endpoints
- **Then** request is authorized
- **And** user data is accessible from token claims

### AC6: Token Expiration
- **Given** a user has an expired JWT token
- **When** they access protected endpoints
- **Then** request is rejected with 401
- **And** error indicates token expiration
```

**Key Practices**:
- ✅ Use **Given-When-Then** format for clarity
- ✅ Make criteria **measurable** (e.g., "24 hours", "bcrypt cost 12")
- ✅ Include **negative cases** (AC4: failed logins)
- ✅ Specify **security requirements** explicitly
- ✅ Define **error behaviors** clearly

---

## 🧪 Phase 2: Generate Test Scaffolds from Spec

**Objective**: Convert acceptance criteria into test function signatures

### TDD Activity: Create Test Structure

Use the `/generate-tests-from-spec` prompt:

```
/generate-tests-from-spec feature=authentication
```

**Generated Output** (`tests/test_authentication.py`):

```python
"""
Test suite for User Authentication

Specification: specs/authentication/spec.md
OpenAPI Spec: specs/authentication/openapi.yaml
"""

import pytest
from httpx import AsyncClient
from app.main import app

# ==================== FIXTURES ====================

@pytest.fixture
async def client():
    """Async HTTP client for API testing."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
def valid_user_data():
    """Valid user registration data."""
    return {
        "email": "test@example.com",
        "password": "SecurePass123!"
    }


# ==================== ACCEPTANCE CRITERIA TESTS ====================

@pytest.mark.asyncio
async def test_ac1_user_registration_creates_account(client, valid_user_data):
    """
    AC1: User Registration
    
    Given a new user provides valid email and password
    When they submit registration
    Then account is created with hashed password
    And user receives confirmation
    
    Spec Reference: specs/authentication/spec.md#AC1
    """
    # Arrange
    # Act
    # Assert
    pytest.fail("Test not implemented yet")


@pytest.mark.asyncio
async def test_ac2_password_is_hashed_with_bcrypt(client, valid_user_data):
    """
    AC2: Password Security
    
    Given a user registers
    When password is stored
    Then password is hashed using bcrypt (cost factor 12)
    And plaintext password is never stored
    
    Spec Reference: specs/authentication/spec.md#AC2
    """
    pytest.fail("Test not implemented yet")


@pytest.mark.asyncio
async def test_ac3_successful_login_returns_jwt_token(client):
    """
    AC3: Successful Login
    
    Given a registered user with valid credentials
    When they attempt login
    Then they receive a JWT token
    And token is valid for 24 hours
    And token contains user ID and role
    
    Spec Reference: specs/authentication/spec.md#AC3
    """
    pytest.fail("Test not implemented yet")


@pytest.mark.asyncio
async def test_ac4_failed_login_returns_401(client):
    """
    AC4: Failed Login Attempts
    
    Given a user provides invalid credentials
    When they attempt login
    Then they receive 401 Unauthorized
    And error message does not reveal which field is incorrect
    And failed attempts are logged
    
    Spec Reference: specs/authentication/spec.md#AC4
    """
    pytest.fail("Test not implemented yet")


@pytest.mark.asyncio
async def test_ac5_valid_token_authorizes_access(client):
    """
    AC5: Token Validation
    
    Given a user has a valid JWT token
    When they access protected endpoints
    Then request is authorized
    And user data is accessible from token claims
    
    Spec Reference: specs/authentication/spec.md#AC5
    """
    pytest.fail("Test not implemented yet")


@pytest.mark.asyncio
async def test_ac6_expired_token_rejects_access(client):
    """
    AC6: Token Expiration
    
    Given a user has an expired JWT token
    When they access protected endpoints
    Then request is rejected with 401
    And error indicates token expiration
    
    Spec Reference: specs/authentication/spec.md#AC6
    """
    pytest.fail("Test not implemented yet")
```

**At this point**: You have test scaffolds but no implementation. All tests fail with "not implemented yet".

---

## 🔴 Phase 3: Write Failing Tests (RED)

**Objective**: Implement one test fully before writing any production code

### TDD Activity: Red Phase

Pick **one acceptance criteria** (start simple — AC1) and write a **complete failing test**:

```python
@pytest.mark.asyncio
async def test_ac1_user_registration_creates_account(client, valid_user_data):
    """
    AC1: User Registration
    
    Spec Reference: specs/authentication/spec.md#AC1
    """
    # Arrange
    email = valid_user_data["email"]
    password = valid_user_data["password"]
    
    # Act
    response = await client.post("/auth/register", json={
        "email": email,
        "password": password
    })
    
    # Assert
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == email
    assert "password" not in data  # Never expose password
    assert "id" in data
    assert "created_at" in data
    
    # Verify password is hashed (part of AC2, but test here)
    from app.database import get_db
    db = next(get_db())
    user = db.query(User).filter_by(email=email).first()
    assert user is not None
    assert user.password != password  # Hashed, not plaintext
    assert user.password.startswith("$2b$")  # bcrypt hash prefix
```

**Run the test**:
```bash
pytest tests/test_authentication.py::test_ac1_user_registration_creates_account -v
```

**Expected Result**: ❌ Test fails (endpoint doesn't exist yet)

---

## 🟢 Phase 4: Implement Minimal Code (GREEN)

**Objective**: Write just enough code to make the test pass

### TDD Activity: Green Phase

**Step 1: Create Data Model**
```python
# app/models/user.py
from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str  # Min 8 chars, will validate in route

class User(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime
    
    class Config:
        from_attributes = True
```

**Step 2: Create API Endpoint**
```python
# app/routes/auth.py
from fastapi import APIRouter, HTTPException, status
from app.models.user import UserCreate, User
from app.services.auth import AuthService
import bcrypt

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=User)
async def register_user(user_data: UserCreate) -> User:
    """
    Register a new user.
    
    OpenAPI: specs/authentication/openapi.yaml#/paths/~1auth~1register/post
    Acceptance Criteria: AC1, AC2 from specs/authentication/spec.md
    """
    # Hash password with bcrypt (cost factor 12)
    hashed_password = bcrypt.hashpw(
        user_data.password.encode(),
        bcrypt.gensalt(rounds=12)
    )
    
    # Create user in database
    service = AuthService()
    user = await service.create_user(
        email=user_data.email,
        password_hash=hashed_password.decode()
    )
    
    return user
```

**Step 3: Create Service Layer**
```python
# app/services/auth.py
from app.database import get_db
from app.database.models import UserModel
from app.models.user import User

class AuthService:
    async def create_user(self, email: str, password_hash: str) -> User:
        db = next(get_db())
        
        # Check for duplicate email
        existing = db.query(UserModel).filter_by(email=email).first()
        if existing:
            raise ValueError("User already exists")
        
        # Create new user
        user_model = UserModel(email=email, password=password_hash)
        db.add(user_model)
        db.commit()
        db.refresh(user_model)
        
        return User.from_orm(user_model)
```

**Run the test again**:
```bash
pytest tests/test_authentication.py::test_ac1_user_registration_creates_account -v
```

**Expected Result**: ✅ Test passes!

---

## 🔵 Phase 5: Refactor (REFACTOR)

**Objective**: Improve code while keeping tests green

### TDD Activity: Refactor Phase

Now that the test passes, refactor for better design:

**Before**:
```python
# Password hashing logic in route (coupling)
hashed_password = bcrypt.hashpw(
    user_data.password.encode(),
    bcrypt.gensalt(rounds=12)
)
```

**After**:
```python
# app/utils/security.py
import bcrypt

class PasswordHasher:
    """Password hashing utility using bcrypt."""
    
    COST_FACTOR = 12
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password with bcrypt (cost factor 12)."""
        return bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt(rounds=PasswordHasher.COST_FACTOR)
        ).decode()
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """Verify password against hash."""
        return bcrypt.checkpw(password.encode(), hashed.encode())

# app/routes/auth.py (refactored)
from app.utils.security import PasswordHasher

@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=User)
async def register_user(user_data: UserCreate) -> User:
    hashed_password = PasswordHasher.hash_password(user_data.password)
    service = AuthService()
    user = await service.create_user(user_data.email, hashed_password)
    return user
```

**Run tests again**:
```bash
pytest tests/test_authentication.py -v
```

**Expected Result**: ✅ Still passing (refactoring didn't break anything)

---

## 🔁 Phase 6: Iterate (RED-GREEN-REFACTOR for Each AC)

Repeat the RED-GREEN-REFACTOR cycle for each acceptance criteria:

### Iteration 2: AC3 — Successful Login

**RED: Write failing test**:
```python
@pytest.mark.asyncio
async def test_ac3_successful_login_returns_jwt_token(client):
    # Arrange: Create user first
    await client.post("/auth/register", json={
        "email": "test@example.com",
        "password": "Pass123!"
    })
    
    # Act: Login
    response = await client.post("/auth/login", json={
        "email": "test@example.com",
        "password": "Pass123!"
    })
    
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    
    # Decode and verify token
    import jwt
    decoded = jwt.decode(data["access_token"], SECRET_KEY, algorithms=["HS256"])
    assert "user_id" in decoded
    assert "role" in decoded
    assert "exp" in decoded
    
    # Verify 24-hour expiration
    from datetime import datetime, timedelta
    exp_time = datetime.fromtimestamp(decoded["exp"])
    now = datetime.utcnow()
    assert (exp_time - now) <= timedelta(hours=24)
```

**GREEN: Implement login endpoint**:
```python
@router.post("/login")
async def login(credentials: UserLogin) -> dict:
    """
    Authenticate user and return JWT token.
    
    OpenAPI: specs/authentication/openapi.yaml#/paths/~1auth~1login/post
    Acceptance Criteria: AC3, AC4 from specs/authentication/spec.md
    """
    service = AuthService()
    user = await service.authenticate(credentials.email, credentials.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"  # Generic message (AC4)
        )
    
    # Generate JWT token
    token = create_jwt_token(user_id=user.id, role=user.role)
    return {"access_token": token, "token_type": "bearer"}


def create_jwt_token(user_id: int, role: str) -> str:
    """Create JWT token valid for 24 hours."""
    from datetime import datetime, timedelta
    import jwt
    
    payload = {
        "user_id": user_id,
        "role": role,
        "exp": datetime.utcnow() + timedelta(hours=24)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")
```

**REFACTOR**: Extract token logic to separate utility

Continue this cycle for AC4, AC5, AC6...

---

## ✅ Phase 7: Validate Against Original Specification

**Objective**: Ensure all acceptance criteria are implemented and tested

### Validation Checklist

Use this checklist to verify:

```markdown
## Acceptance Criteria Coverage

- [x] AC1: User Registration
  - [x] Test implemented: `test_ac1_user_registration_creates_account`
  - [x] Code implemented: `/auth/register` endpoint
  - [x] Test passing: ✅

- [x] AC2: Password Security
  - [x] Test implemented: `test_ac2_password_is_hashed_with_bcrypt`
  - [x] Code implemented: `PasswordHasher` utility
  - [x] Test passing: ✅

- [x] AC3: Successful Login
  - [x] Test implemented: `test_ac3_successful_login_returns_jwt_token`
  - [x] Code implemented: `/auth/login` endpoint with JWT
  - [x] Test passing: ✅

- [x] AC4: Failed Login Attempts
  - [x] Test implemented: `test_ac4_failed_login_returns_401`
  - [x] Code implemented: Error handling in login
  - [x] Test passing: ✅
  - [x] Logging implemented: ✅

- [x] AC5: Token Validation
  - [x] Test implemented: `test_ac5_valid_token_authorizes_access`
  - [x] Code implemented: Authentication middleware
  - [x] Test passing: ✅

- [x] AC6: Token Expiration
  - [x] Test implemented: `test_ac6_expired_token_rejects_access`
  - [x] Code implemented: Token expiration check
  - [x] Test passing: ✅
```

**Run Full Test Suite**:
```bash
pytest tests/test_authentication.py -v --cov=app.auth --cov-report=term-missing
```

**Expected Output**:
```
tests/test_authentication.py::test_ac1_user_registration_creates_account PASSED
tests/test_authentication.py::test_ac2_password_is_hashed_with_bcrypt PASSED
tests/test_authentication.py::test_ac3_successful_login_returns_jwt_token PASSED
tests/test_authentication.py::test_ac4_failed_login_returns_401 PASSED
tests/test_authentication.py::test_ac5_valid_token_authorizes_access PASSED
tests/test_authentication.py::test_ac6_expired_token_rejects_access PASSED

---------- coverage: 92% of app/auth/* ----------
```

---

## 🎯 Best Practices for SDD + TDD

### 1. Write Specifications with TDD in Mind

✅ **DO**:
- Use Given-When-Then format for acceptance criteria
- Make criteria measurable and testable
- Include negative test cases
- Specify exact error codes and messages
- Define performance requirements quantitatively

❌ **DON'T**:
- Write vague criteria ("should work well")
- Leave edge cases unspecified
- Forget error scenarios
- Make criteria too broad to test

### 2. Generate Test Scaffolds from Specs

✅ **DO**:
- Use `/generate-tests-from-spec` to create test structure
- Map each AC to at least one test function
- Include AC reference in test docstrings
- Create fixtures for common test data

❌ **DON'T**:
- Write tests without reading the spec
- Skip test generation step
- Forget to reference AC in tests

### 3. Follow Red-Green-Refactor Discipline

✅ **DO**:
- Write ONE failing test at a time
- Implement MINIMAL code to pass
- Refactor AFTER test passes
- Run tests after each change
- Commit on green tests

❌ **DON'T**:
- Write multiple tests before implementing
- Over-engineer the first implementation
- Refactor with failing tests
- Skip running tests frequently

### 4. Keep Specs and Tests Synchronized

✅ **DO**:
- Update specification when requirements change
- Regenerate tests from updated spec
- Use spec validation hooks
- Automate spec-code drift detection

❌ **DON'T**:
- Change code without updating spec
- Delete acceptance criteria without removing tests
- Let spec and code diverge

---

## 🛠️ Tools and Automation

### GitHub Copilot Customizations

Use these customizations to streamline SDD + TDD workflow:

**1. Instruction for Always-On Standards**:
```markdown
# .github/instructions/sdd-tdd-standards.instructions.md

Always follow SDD + TDD practices:
1. Reference acceptance criteria in test docstrings
2. Use AAA pattern (Arrange-Act-Assert)
3. Map each AC to test function(s)
4. Run tests after each implementation
5. Update spec when requirements change
```

**2. Prompt for Test Generation**:
```
/generate-tests-from-spec feature=<feature_name>
```

**3. Skill for Complete Workflow**:
```
/spec-to-implementation feature=<feature_name>
```

**4. Hook for Spec Validation**:
```json
{
  "event": "PreToolUse",
  "tool": "write_to_file",
  "pattern": "specs/**/*.md",
  "command": "python scripts/validate_spec.py {file}",
  "blocking": true
}
```

### CI/CD Integration

```yaml
# .github/workflows/sdd-tdd-validation.yml
name: SDD + TDD Validation

on: [push, pull_request]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Validate OpenAPI Specs
        run: npx @apidevtools/swagger-cli validate specs/**/openapi.yaml
      
      - name: Run Tests
        run: pytest tests/ -v --cov=app --cov-report=xml
      
      - name: Check Coverage
        run: |
          coverage report --fail-under=80
      
      - name: Detect Spec Drift
        run: python scripts/detect_spec_drift.py
      
      - name: Verify AC Coverage
        run: python scripts/check_ac_coverage.py
```

---

## 📊 Success Metrics

Track these metrics to measure SDD + TDD effectiveness:

| Metric | Target | How to Measure |
|--------|--------|----------------|
| Test Coverage | >= 80% | `pytest --cov=app` |
| AC Coverage | 100% | Script comparing spec to tests |
| Spec-Code Drift | 0 endpoints | Automated drift detection |
| Test Pass Rate | 100% | CI/CD pipeline |
| Defect Escape Rate | < 5% | Post-release bugs |
| Time to Implement | Baseline ± 20% | Story points / velocity |

---

## 🎓 Complete Example: End-to-End

See [examples/spec-driven-api/](../../examples/spec-driven-api/) for a complete project demonstrating SDD + TDD:

- ✅ Full specification with 20+ acceptance criteria
- ✅ OpenAPI 3.0 schema
- ✅ 50+ test functions (AAA pattern)
- ✅ FastAPI implementation with 90% coverage
- ✅ Automated spec validation
- ✅ CI/CD pipeline with quality gates

---

## 📚 Related Resources

### Documentation
- [Spec-Driven Development Guide](../getting-started/spec-driven-development.md)
- [TDD with Copilot](../features/test-driven-development.md)
- [OpenAPI Best Practices](https://swagger.io/resources/articles/best-practices-in-api-design/)

### Templates
- [Spec-First API Instructions](../../templates/instructions/spec-first-api-design.instructions.md)
- [Generate OpenAPI Spec Prompt](../../templates/prompts/generate-openapi-spec.prompt.md)
- [Generate Tests from Spec Prompt](../../templates/prompts/generate-tests-from-spec.prompt.md)
- [Spec-to-Implementation Skill](../../templates/skills/spec-to-implementation/)

### Tools
- [Spec Kit](https://github.com/github/spec-kit) — Official SDD toolkit
- [pytest](https://docs.pytest.org/) — Python testing framework
- [FastAPI](https://fastapi.tiangolo.com/) — Modern Python web framework

---

**Next Steps**:
1. Try the [Quick Start Example](#-complete-example-end-to-end)
2. Apply SDD + TDD to your next feature
3. Measure your results and iterate
4. Share your experience with the team

**Remember**: Specifications are your blueprint. Tests are your safety net. Together, they enable confident, AI-assisted development at speed.
