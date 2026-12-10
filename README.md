# Community Feedback API 🦙

A REST API for collecting and managing community feedback, built with FastAPI and developed with AI-assisted engineering workflows.

This project demonstrates how to combine **Kiro Specs, Steering, Hooks, and automated testing** to build a small, structured, and testable REST API.

## Features

- Submit community feedback.
- List all feedback entries.
- Retrieve feedback by ID.
- Update feedback status.
- Validate incoming data.
- Handle HTTP errors consistently.
- Run automated integration tests with an isolated SQLite database.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11.5 | Tested runtime |
| FastAPI | REST API framework |
| SQLAlchemy 2.x | Database ORM |
| Pydantic 2.x | Data validation |
| SQLite | Local database |
| Pytest | Automated testing |

## Prerequisites

- Python 3.11.5
- pip
- Git

Python 3.11.5 is the version used for the documented test execution. Other Python versions have not yet been fully validated.

## Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd community-feedback-api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it.

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Git Bash:

```bash
source .venv/Scripts/activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the API

Start the development server:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/feedback` | Create feedback |
| GET | `/feedback` | List feedback |
| GET | `/feedback/{id}` | Retrieve feedback by ID |
| PATCH | `/feedback/{id}` | Update feedback status |

### Feedback categories

- `bug`
- `idea`
- `question`

### Feedback statuses

- `new`
- `triaged`
- `resolved`

### Example: Create feedback

```json
{
  "message": "I would like more AWS workshops.",
  "category": "idea"
}
```

Expected response: `201 Created`.

### Example: Update feedback status

```json
{
  "status": "triaged"
}
```

Expected response: `200 OK`.

## Running Tests

Run the complete test suite:

```bash
python -m pytest -q
```

For detailed test output:

```bash
python -m pytest -v
```

### Verified test results

Latest documented execution:

```text
14 passed, 2 warnings in 1.81s
```

Test scenarios cover:

- Successful feedback creation.
- Input validation.
- Missing required fields.
- Invalid categories and statuses.
- Listing feedback.
- Retrieving existing and missing records.
- Updating feedback status.
- HTTP error responses.

### Test isolation

Integration tests use fixtures from `tests/conftest.py` and a temporary SQLite database.

The test configuration overrides the application's database dependency, keeping test data separate from the development database.

## AI-Assisted Engineering with Kiro

This project was developed using Kiro to explore a structured agent-assisted development workflow.

### Specs

Two feature specifications were created:

- `community-feedback-api`: requirements, technical design, and implementation tasks.
- `document-test-execution-in-readme`: documentation-related requirements and tasks.

Each specification uses a Requirements-First workflow.

### Steering

The project uses persistent development instructions in:

`.kiro/steering/project-standards.md`

These instructions define:

- Project purpose and technology stack.
- Architecture conventions.
- Coding standards.
- Security considerations.
- Testing expectations.

### Hooks

A Post Task Execution Hook is configured at:

`.kiro/hooks/run-tests-after-spec-task.json`

It uses:

```bash
python -m pytest -q
```

The configured timeout is 120 seconds.

**Verification note:** The Hook configuration has been created and its JSON syntax validated. Automatic execution after a Spec task remains pending verification.

## Project Structure

```text
community-feedback-api/
│
├── .kiro/
│   ├── hooks/
│   │   └── run-tests-after-spec-task.json
│   ├── specs/
│   │   ├── community-feedback-api/
│   │   │   ├── requirements.md
│   │   │   ├── design.md
│   │   │   ├── tasks.md
│   │   │   └── .config.kiro
│   │   └── document-test-execution-in-readme/
│   │       ├── requirements.md
│   │       ├── design.md
│   │       ├── tasks.md
│   │       └── .config.kiro
│   └── steering/
│       └── project-standards.md
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routes/
│       ├── __init__.py
│       └── feedback.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_feedback.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Security Considerations

- Input validation using Pydantic.
- SQLAlchemy ORM for database operations.
- No internal stack traces exposed through API responses.
- No secrets or credentials committed to the repository.
- Local database and temporary files excluded through `.gitignore`.

Authentication and authorization are intentionally outside the scope of this educational project.

## Project Status

- [x] Project structure created.
- [x] Database layer implemented.
- [x] Pydantic schemas implemented.
- [x] REST endpoints implemented.
- [x] Automated integration tests created.
- [x] 14 tests passed.
- [x] Kiro Specs and Steering documented.
- [x] Hook configuration created.
- [ ] Automatic Hook execution verified.
- [ ] Public GitHub repository published.

---

Built as a practical experiment in AI-assisted software engineering.

**Code with heart — Create with soul.** 💜