# Candidate Application API

## Overview

This project is a REST API for submitting and managing job applications. It allows candidates to apply to active job openings and provides endpoints for listing jobs and retrieving submitted applications.

The API is built with FastAPI and SQLAlchemy, includes input validation, pagination, and automated tests, and exposes interactive documentation via Swagger UI.

---

## Tech Stack

- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest

---

## Project Structure

SCIP/
├── app/
│   ├── main.py          # FastAPI app and routes
│   ├── database.py      # Database setup and session management
│   ├── models.py        # SQLAlchemy ORM models
│   ├── schemas.py       # Pydantic request/response schemas
│   ├── crud.py          # Database access logic
│   └── tests/
│       └── test_applications.py
├── requirements.txt
└── README.md

---

## Data Models

### Job

Represents an open job position.

Fields:
- id
- title
- department
- description
- is_active

---

### Application

Represents a candidate’s application to a job.

Fields:
- id
- job_id
- candidate_name
- email
- resume_file_path
- cover_letter
- submitted_date

---

## API Endpoints

### GET /api/jobs/

Returns a paginated list of active job openings.

Query parameters:
- skip (integer, default: 0)
- limit (integer, default: 10, max: 100)

Responses:
- 200 OK
- 422 Validation Error

---

### POST /api/applications/

Submits a new job application.

Request body example:

{
  "job_id": 1,
  "candidate_name": "Jane Doe",
  "email": "jane@example.com",
  "resume_file_path": "/resumes/jane.pdf",
  "cover_letter": "Looking forward to this role"
}

Behavior:
- Validates required fields
- Validates email format
- Verifies job existence
- Persists the application
- Automatically generates submission timestamp

Responses:
- 201 Created
- 404 Job not found
- 422 Validation Error

---

### GET /api/applications/{app_id}

Retrieves a specific application by ID.

Responses:
- 200 OK
- 404 Not found

---

## Validation and Error Handling

- Required fields are enforced via Pydantic
- Email format is validated automatically
- Invalid input returns 422 errors
- Missing resources return 404 errors

---

## Running the Application

1. Create and activate a virtual environment:

python3 -m venv venv  
source venv/bin/activate  

2. Install dependencies:

pip install -r requirements.txt  

3. Start the server:

uvicorn app.main:app --reload  

The API will be available at:

http://127.0.0.1:8000

Interactive API documentation is available at:

http://127.0.0.1:8000/docs

---

## Seeding Sample Data

At least one job must exist before submitting applications.

Run:

python

Then execute:

from app.database import SessionLocal  
from app.models import Job  

db = SessionLocal()  
db.add(Job(  
    title="Backend Engineer",  
    department="Engineering",  
    description="API development",  
    is_active=True  
))  
db.commit()  
db.close()  

---

## Running Tests

From the project root, run:

python -m pytest  

All tests should pass.

---

## Notes

- SQLite is used for simplicity but can be replaced with PostgreSQL
- Pagination is implemented for job listings
- Automated tests cover the main success path and validation cases

This project is intentionally minimal and focused to demonstrate clean API design, validation, persistence, and testing practices.
