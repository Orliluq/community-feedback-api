---
inclusion: always
---

# Community Feedback API - Project Standards

## Project purpose
A REST API to collect and manage community feedback.

## Technology stack
- Python 3.11 (tested with Python 3.11.5)
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- Pytest

## Architecture
- Keep API routes separate from database models.
- Use Pydantic schemas for request and response validation.
- Keep database configuration centralized.
- Use dependency injection where appropriate.

## Code quality
- Use Python type hints.
- Follow PEP 8.
- Keep functions small and focused.
- Avoid unnecessary dependencies.
- Write automated tests for every endpoint.

## Security
- Validate all incoming data.
- Never expose secrets or credentials.
- Never return internal stack traces to API clients.
- Use ORM queries instead of raw SQL concatenation.
- Do not log the content of user feedback.

## Testing
- Use Pytest.
- Use an isolated temporary database for tests.
- Verify successful requests and error responses.
- Run the complete test suite before considering a task complete.