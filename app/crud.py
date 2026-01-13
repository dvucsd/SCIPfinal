from sqlalchemy.orm import Session
from . import models, schemas


def get_active_jobs(db: Session, skip: int = 0, limit: int = 10):
    return (
        db.query(models.Job)
        .filter(models.Job.is_active == True)
        .offset(skip)
        .limit(limit)
        .all()
    )


def create_application(db: Session, application: schemas.ApplicationCreate):
    job = db.query(models.Job).filter(models.Job.id == application.job_id).first()
    if not job:
        return None

    db_app = models.Application(**application.dict())
    db.add(db_app)
    db.commit()
    db.refresh(db_app)
    return db_app


def get_application(db: Session, app_id: int):
    return db.query(models.Application).filter(models.Application.id == app_id).first()
