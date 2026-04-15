---
name: 'API Design Standards'
description: 'REST API design conventions and best practices'
applyTo: '**/api/**/*.py'
---

# REST API Design Standards

## Framework: FastAPI
Use FastAPI for all REST APIs with proper type hints and validation.

## URL Structure

### Resource Naming
- Use plural nouns: `/users`, `/posts`, `/comments`
- Use kebab-case for multi-word resources: `/api-keys`, `/user-profiles`
- Nest resources for relationships: `/users/{id}/posts`
- Maximum 2 levels of nesting

### HTTP Methods
| Method | Purpose | Example |
|--------|---------|---------|
| GET | Retrieve resource(s) | `GET /users`, `GET /users/{id}` |
| POST | Create resource | `POST /users` |
| PUT | Update entire resource | `PUT /users/{id}` |
| PATCH | Partial update | `PATCH /users/{id}` |
| DELETE | Delete resource | `DELETE /users/{id}` |

## Request/Response Models

### Use Pydantic for Validation
```python
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    """Request model for creating a user."""
    email: EmailStr
    name: str = Field(..., min_length=1, max_length=100)
    age: Optional[int] = Field(None, ge=0, le=150)

class UserResponse(BaseModel):
    """Response model for user data."""
    id: int
    email: str
    name: str
    age: Optional[int]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True  # For SQLAlchemy models
```

## Endpoint Structure

### Router Organization
```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={404: {"description": "Not found"}},
)

@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
    description="Create a new user with email and name",
)
async def create_user(
    user: UserCreate,
    db: Session = Depends(get_db),
) -> UserResponse:
    """
    Create a new user.
    
    Args:
        user: User creation data
        db: Database session
        
    Returns:
        Created user data
        
    Raises:
        HTTPException: If email already exists
    """
    # Check if user exists
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create user
    db_user = User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user
```

## Status Codes

### Standard Usage
| Code | Meaning | When to Use |
|------|---------|-------------|
| 200 | OK | Successful GET, PUT, PATCH |
| 201 | Created | Successful POST |
| 204 | No Content | Successful DELETE |
| 400 | Bad Request | Validation error |
| 401 | Unauthorized | Missing/invalid authentication |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource doesn't exist |
| 409 | Conflict | Resource conflict (duplicate) |
| 422 | Unprocessable Entity | Pydantic validation error |
| 500 | Internal Server Error | Server error |

## Error Responses

### Standard Error Format
```python
from fastapi import HTTPException

class ErrorResponse(BaseModel):
    """Standard error response model."""
    detail: str
    error_code: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)

# Usage
raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="User not found",
)
```

## Pagination

### Query Parameters
```python
from fastapi import Query

@router.get("/", response_model=PaginatedUserResponse)
async def list_users(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=100, description="Number of records to return"),
    db: Session = Depends(get_db),
):
    """List users with pagination."""
    users = db.query(User).offset(skip).limit(limit).all()
    total = db.query(User).count()
    
    return {
        "items": users,
        "total": total,
        "skip": skip,
        "limit": limit,
    }

class PaginatedUserResponse(BaseModel):
    """Paginated response model."""
    items: list[UserResponse]
    total: int
    skip: int
    limit: int
```

## Filtering and Sorting

### Query Parameters
```python
from typing import Optional
from enum import Enum

class SortOrder(str, Enum):
    asc = "asc"
    desc = "desc"

@router.get("/", response_model=list[UserResponse])
async def list_users(
    email: Optional[str] = Query(None, description="Filter by email"),
    min_age: Optional[int] = Query(None, ge=0),
    sort_by: Optional[str] = Query("created_at", regex="^(name|email|created_at)$"),
    sort_order: SortOrder = Query(SortOrder.desc),
    db: Session = Depends(get_db),
):
    """List users with filtering and sorting."""
    query = db.query(User)
    
    if email:
        query = query.filter(User.email.contains(email))
    if min_age:
        query = query.filter(User.age >= min_age)
    
    # Sorting
    order_column = getattr(User, sort_by)
    if sort_order == SortOrder.desc:
        query = query.order_by(order_column.desc())
    else:
        query = query.order_by(order_column.asc())
    
    return query.all()
```

## Authentication & Authorization

### Dependency Injection
```python
from fastapi import Depends, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(security),
    db: Session = Depends(get_db),
) -> User:
    """Get current authenticated user."""
    token = credentials.credentials
    user = verify_token(token, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )
    return user

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: User = Depends(get_current_user),
):
    """Get current user information."""
    return current_user
```

## Versioning

### URL Path Versioning
```python
# v1 router
router_v1 = APIRouter(prefix="/api/v1")
router_v1.include_router(users.router)

# v2 router
router_v2 = APIRouter(prefix="/api/v2")
router_v2.include_router(users_v2.router)

# Main app
app = FastAPI()
app.include_router(router_v1)
app.include_router(router_v2)
```

## Documentation

### OpenAPI Tags and Descriptions
```python
tags_metadata = [
    {
        "name": "users",
        "description": "Operations with users. Authentication required.",
    },
    {
        "name": "posts",
        "description": "Manage posts",
    },
]

app = FastAPI(
    title="My API",
    description="API for MyApp",
    version="1.0.0",
    openapi_tags=tags_metadata,
)
```

## Testing

### TestClient
```python
from fastapi.testclient import TestClient

def test_create_user():
    """Test user creation endpoint."""
    response = client.post(
        "/users/",
        json={"email": "test@example.com", "name": "Test User"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "id" in data
```

## Best Practices
- ✅ Use proper HTTP status codes
- ✅ Validate all inputs with Pydantic
- ✅ Use dependency injection for shared logic
- ✅ Implement pagination for list endpoints
- ✅ Version your API
- ✅ Document with OpenAPI/Swagger
- ✅ Use async/await for I/O operations
- ✅ Implement rate limiting
- ❌ Don't expose internal IDs (use UUIDs or slugs)
- ❌ Don't return stack traces in production
- ❌ Don't trust client input without validation
