"""SQLAlchemy database models."""
from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base


class Feedback(Base):
    """
    Feedback entry model.
    
    Stores user feedback with categorization and status tracking.
    """
    __tablename__ = "feedback"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    message = Column(String(1000), nullable=False)
    category = Column(String(50), nullable=False)  # bug, idea, question
    status = Column(String(50), nullable=False, default="new")  # new, triaged, resolved
    created_at = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
