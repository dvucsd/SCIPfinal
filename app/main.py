from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from . import models, schemas, crud

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Candidate Application API")


@app.get("/api/jobs/", response_model=list[schemas.JobOut])
def list_jobs(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=100),
    db: Session = Depends(get_db),
):
    return crud.get_active_jobs(db, skip=skip, limit=limit)


@app.post("/api/applications/", response_model=schemas.ApplicationOut, status_code=201)
def submit_application(
    application: schemas.ApplicationCreate,
    db: Session = Depends(get_db),
):
    result = crud.create_application(db, application)
    if not result:
        raise HTTPException(status_code=404, detail="Job not found")
    return result


@app.get("/api/applications/{app_id}/", response_model=schemas.ApplicationOut)
def get_application(app_id: int, db: Session = Depends(get_db)):
    application = crud.get_application(db, app_id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application
