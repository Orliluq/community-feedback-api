"""Pydantic schemas for request validation and response serialization."""
from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field, ConfigDict


class CategoryEnum(str, Enum):
    """Valid feedback categories."""
    bug = "bug"
    idea = "idea"
    question = "question"


class StatusEnum(str, Enum):
    """Valid feedback statuses."""
    new = "new"
    triaged = "triaged"
    resolved = "resolved"



class FeedbackCreate(BaseModel):
    """Schema for creating new feedback entries."""
    message: str = Field(..., min_length=1, max_length=1000)
    category: CategoryEnum



class FeedbackUpdate(BaseModel):
    """Schema for updating feedback status."""
    status: StatusEnum



class FeedbackResponse(BaseModel):
    """Schema for feedback responses."""
    model_config = ConfigDict(from_attributes=True)  # Enable ORM mode for SQLAlchemy models
    
    id: int
    message: str
    category: str
    status: str
    created_at: datetime
