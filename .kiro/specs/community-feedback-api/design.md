# Design Document

## Overview

The Community Feedback API is a REST API built with FastAPI that provides endpoints for creating, reading, and updating feedback entries. The design follows a layered architecture pattern with clear separation between API routes, business logic, data access, and validation layers.

The system uses SQLite for persistence, SQLAlchemy as the ORM, and Pydantic for request/response validation. All acceptance criteria are covered through automated Pytest-based integration tests that use an isolated test database.

## Key Design Decisions

1. **Layered Architecture**: Separate modules for routes, models, schemas, and database configuration to maintain modularity and testability.

2. **Pydantic Validation**: Use Pydantic models with constrained types to enforce message length (1-1000 characters) and enum validation for categories and statuses.

3. **SQLAlchemy ORM**: Define database models using SQLAlchemy declarative base to provide type-safe data access and automatic schema management.

4. **FastAPI Exception Handling**: Use HTTPException for 404 responses and rely on FastAPI's automatic validation for 422 responses.

5. **Test Database Isolation**: Use pytest fixtures to create a temporary SQLite database for each test session, ensuring tests don't interfere with development data.

6. **No Authentication**: Authentication is explicitly out of scope for this educational project.

## Architecture

```mermaid
graph TB
    Client[HTTP Client]
    
    subgraph FastAPI Application
        Routes[API Routes<br/>feedback.py]
        Schemas[Pydantic Schemas<br/>schemas.py]
        Models[SQLAlchemy Models<br/>models.py]
        DB[Database Config<br/>database.py]
    end
    
    Storage[(SQLite Database)]
    
    Client -->|HTTP Request| Routes
    Routes -->|Validate| Schemas
    Routes -->|Query/Update| Models
    Models -->|Session| DB
    DB -->|Connection| Storage
    Routes -->|HTTP Response| Client
```

### Component Responsibilities

- **main.py**: Application entry point, creates FastAPI app instance
- **database.py**: Database engine, session factory, and base class configuration
- **models.py**: SQLAlchemy ORM models defining the database schema
- **schemas.py**: Pydantic models for request validation and response serialization
- **routes/feedback.py**: API endpoint implementations for CRUD operations
- **tests/**: Pytest-based integration tests with isolated test database

## Components and Interfaces

### Database Layer (database.py)

**Purpose**: Provides database connection management and session lifecycle.

**Interface**:
```python
# Database configuration
SQLALCHEMY_DATABASE_URL: str  # Connection string
engine: Engine                 # SQLAlchemy engine
SessionLocal: sessionmaker     # Session factory
Base: declarative_base         # ORM base class

# Dependency for route handlers
def get_db() -> Generator[Session, None, None]:
    """Yields database session, ensures cleanup"""
```

**Dependencies**: SQLAlchemy

---

### Models Layer (models.py)

**Purpose**: Defines the database schema using SQLAlchemy ORM.

**Interface**:
```python
class Feedback(Base):
    id: Mapped[int]
    message: Mapped[str]
    category: Mapped[str]
    status: Mapped[str]
    created_at: Mapped[datetime]
```

**Dependencies**: database.Base, SQLAlchemy, datetime

---

### Schemas Layer (schemas.py)

**Purpose**: Request validation and response serialization using Pydantic.

**Interface**:
```python
class CategoryEnum(str, Enum):
    bug = "bug"
    idea = "idea"
    question = "question"

class StatusEnum(str, Enum):
    new = "new"
    triaged = "triaged"
    resolved = "resolved"

class FeedbackCreate(BaseModel):
    message: str  # Constrained 1-1000 chars
    category: CategoryEnum

class FeedbackUpdate(BaseModel):
    status: StatusEnum

class FeedbackResponse(BaseModel):
    id: int
    message: str
    category: str
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True  # Enable ORM mode
```

**Dependencies**: Pydantic, Enum, datetime

---

### Routes Layer (routes/feedback.py)

**Purpose**: Implements HTTP endpoints for feedback operations.

**Interface**:
```python
@router.post("/feedback", status_code=201, response_model=FeedbackResponse)
def create_feedback(feedback: FeedbackCreate, db: Session = Depends(get_db)) -> Feedback

@router.get("/feedback", response_model=List[FeedbackResponse])
def list_feedback(db: Session = Depends(get_db)) -> List[Feedback]

@router.get("/feedback/{feedback_id}", response_model=FeedbackResponse)
def get_feedback(feedback_id: int, db: Session = Depends(get_db)) -> Feedback

@router.patch("/feedback/{feedback_id}", response_model=FeedbackResponse)
def update_feedback_status(feedback_id: int, update: FeedbackUpdate, db: Session = Depends(get_db)) -> Feedback
```

**Dependencies**: FastAPI, schemas, models, database.get_db

---

### Application Layer (main.py)

**Purpose**: Application initialization and route registration.

**Interface**:
```python
app: FastAPI  # Application instance

# Lifecycle hook
@app.on_event("startup")
def startup() -> None:
    """Creates database tables on startup"""
```

**Dependencies**: FastAPI, database, routes

## Data Models

### Database Model (SQLAlchemy)

```python
class Feedback(Base):
    __tablename__ = "feedback"
    
    id: int (Primary Key, Auto-increment)
    message: str (Not Null, 1-1000 characters)
    category: str (Not Null, Enum: bug, idea, question)
    status: str (Not Null, Default: "new", Enum: new, triaged, resolved)
    created_at: datetime (Not Null, Default: current timestamp)
```

### Pydantic Schemas

**FeedbackCreate** (Request body for POST /feedback)
- message: str (min_length=1, max_length=1000)
- category: CategoryEnum (bug, idea, question)

**FeedbackUpdate** (Request body for PATCH /feedback/{id})
- status: StatusEnum (new, triaged, resolved)

**FeedbackResponse** (Response body for all endpoints)
- id: int
- message: str
- category: str
- status: str
- created_at: datetime

## API Endpoints

### POST /feedback
**Purpose**: Create a new feedback entry  
**Request Body**: FeedbackCreate schema  
**Success Response**: 201 Created with FeedbackResponse  
**Error Responses**:
- 422 Unprocessable Entity: Invalid message length, invalid category, or missing required fields

**Validates**: Requirements 1.1, 1.2, 1.3, 1.4, 1.5

---

### GET /feedback
**Purpose**: Retrieve all feedback entries  
**Request Body**: None  
**Success Response**: 200 OK with list of FeedbackResponse  
**Error Responses**: None (empty list if no entries)

**Validates**: Requirements 2.1, 2.2

---

### GET /feedback/{id}
**Purpose**: Retrieve a single feedback entry by ID  
**Path Parameter**: id (integer)  
**Success Response**: 200 OK with FeedbackResponse  
**Error Responses**:
- 404 Not Found: Feedback ID does not exist
- 422 Unprocessable Entity: Invalid ID format (non-integer)

**Validates**: Requirements 3.1, 3.2, 3.3

---

### PATCH /feedback/{id}
**Purpose**: Update the status of a feedback entry  
**Path Parameter**: id (integer)  
**Request Body**: FeedbackUpdate schema  
**Success Response**: 200 OK with FeedbackResponse  
**Error Responses**:
- 404 Not Found: Feedback ID does not exist
- 422 Unprocessable Entity: Invalid status value or missing status field

**Validates**: Requirements 4.1, 4.2, 4.3, 4.4

## Error Handling

### Validation Errors (422)
FastAPI automatically handles Pydantic validation errors and returns structured error responses with field-level details. This satisfies Requirement 5.1.

Example validation error response:
```json
{
  "detail": [
    {
      "loc": ["body", "message"],
      "msg": "ensure this value has at most 1000 characters",
      "type": "value_error.any_str.max_length"
    }
  ]
}
```

### Not Found Errors (404)
Routes raise HTTPException(status_code=404, detail="Feedback not found") when querying for non-existent IDs.

### Internal Server Errors (500)
FastAPI's default exception handler catches unhandled exceptions and returns 500 responses without exposing stack traces to clients, satisfying Requirement 5.2.

## Database Configuration

### Development Database
- **Location**: `./feedback.db` (SQLite file in project root)
- **Creation**: Automatically created when the application starts if it doesn't exist
- **Schema**: Managed by SQLAlchemy's `Base.metadata.create_all()`

### Test Database
- **Location**: Temporary file created by pytest fixture using `tempfile.NamedTemporaryFile()`
- **Isolation**: Each test session gets a fresh database with no existing data
- **Cleanup**: Automatically deleted when tests complete
- **Override**: Test fixtures override the `get_db` dependency to use the test database

## Testing Strategy

### Integration Tests
All tests are integration tests that exercise the full stack from HTTP request to database and back. This approach validates that all layers work together correctly.

### Test Coverage
Tests verify each acceptance criterion:

1. **Feedback Submission Tests** (Req 1.1-1.5, 6.1, 6.2)
   - Valid feedback creation returns 201
   - Invalid category returns 422
   - Message too short returns 422
   - Message too long returns 422
   - Missing fields return 422

2. **List Feedback Tests** (Req 2.1-2.2, 6.3)
   - List returns all entries with 200
   - List returns empty array when no entries exist

3. **Retrieve by ID Tests** (Req 3.1-3.3, 6.3)
   - Valid ID returns 200 with entry
   - Non-existent ID returns 404
   - Invalid ID format returns 422

4. **Status Update Tests** (Req 4.1-4.4, 6.4)
   - Valid status update returns 200
   - Invalid status returns 422
   - Non-existent ID returns 404
   - Missing status field returns 422

5. **Database Isolation** (Req 6.5)
   - Test fixture creates temporary database
   - Tests don't affect development database

### Test Framework
- **pytest**: Test runner and fixture management
- **TestClient**: FastAPI's test client for making HTTP requests
- **tempfile**: Creates isolated temporary database files

## Security Considerations

1. **Input Validation**: All inputs validated through Pydantic schemas with constrained types
2. **SQL Injection Prevention**: SQLAlchemy ORM prevents SQL injection by using parameterized queries
3. **No Stack Trace Exposure**: FastAPI's default error handling prevents internal details from leaking
4. **No Logging of Feedback Content**: Per project standards, user feedback content is never logged

## Project Structure

```
community-feedback-api/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application instance
│   ├── database.py          # Database configuration
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   └── routes/
│       ├── __init__.py
│       └── feedback.py      # Feedback endpoints
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Pytest fixtures
│   └── test_feedback.py     # Integration tests
├── requirements.txt         # Python dependencies
└── feedback.db              # SQLite database (created at runtime)
```

## Dependencies

```
fastapi>=0.104.0
uvicorn>=0.24.0
sqlalchemy>=2.0.0
pydantic>=2.0.0
pytest>=7.4.0
httpx>=0.25.0  # Required by TestClient
```
