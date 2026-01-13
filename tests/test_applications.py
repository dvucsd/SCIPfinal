from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal, Base, engine
from app import models

client = TestClient(app)


def setup_module():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    job = models.Job(
        title="Backend Engineer",
        department="Engineering",
        description="API development",
        is_active=True,
    )
    db.add(job)
    db.commit()
    db.close()


def test_create_application_success():
    response = client.post(
        "/api/applications/",
        json={
            "job_id": 1,
            "candidate_name": "John Doe",
            "email": "john@example.com",
            "resume_file_path": "/resumes/john.pdf",
            "cover_letter": "Hello",
        },
    )
    assert response.status_code == 201
    assert response.json()["candidate_name"] == "John Doe"


def test_create_application_invalid_email():
    response = client.post(
        "/api/applications/",
        json={
            "job_id": 1,
            "candidate_name": "Jane",
            "email": "not-an-email",
        },
    )
    assert response.status_code == 422


def test_create_application_missing_job():
    response = client.post(
        "/api/applications/",
        json={
            "job_id": 999,
            "candidate_name": "Jake",
            "email": "jake@example.com",
        },
    )
    assert response.status_code == 404
