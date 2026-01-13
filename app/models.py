from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    department = Column(String, nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)

    applications = relationship("Application", back_populates="job")


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    candidate_name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    resume_file_path = Column(String)
    cover_letter = Column(Text)
    submitted_date = Column(DateTime, default=datetime.utcnow)

    job = relationship("Job", back_populates="applications")
