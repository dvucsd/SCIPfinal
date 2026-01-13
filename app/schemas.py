from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class JobOut(BaseModel):
    id: int
    title: str
    department: str
    description: Optional[str]

    class Config:
        orm_mode = True


class ApplicationCreate(BaseModel):
    job_id: int
    candidate_name: str
    email: EmailStr
    resume_file_path: Optional[str] = None
    cover_letter: Optional[str] = None


class ApplicationOut(BaseModel):
    id: int
    job_id: int
    candidate_name: str
    email: str
    resume_file_path: Optional[str]
    cover_letter: Optional[str]
    submitted_date: datetime

    class Config:
        orm_mode = True
