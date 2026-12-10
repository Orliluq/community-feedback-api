"""Feedback API routes."""
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Feedback
from app.schemas import FeedbackCreate, FeedbackUpdate, FeedbackResponse

router = APIRouter()



@router.post("/feedback", status_code=201, response_model=FeedbackResponse)
def create_feedback(feedback: FeedbackCreate, db: Session = Depends(get_db)):
    """
    Create a new feedback entry.
    
    - **message**: Feedback message (1-1000 characters)
    - **category**: Feedback category (bug, idea, or question)
    
    Returns the created feedback with status "new".
    """
    db_feedback = Feedback(
        message=feedback.message,
        category=feedback.category.value,
        status="new"
    )
    db.add(db_feedback)
    db.commit()
    db.refresh(db_feedback)
    return db_feedback



@router.get("/feedback", response_model=List[FeedbackResponse])
def list_feedback(db: Session = Depends(get_db)):
    """
    Retrieve all feedback entries.
    
    Returns a list of all feedback entries, or an empty list if none exist.
    """
    feedback_list = db.query(Feedback).all()
    return feedback_list



@router.get("/feedback/{feedback_id}", response_model=FeedbackResponse)
def get_feedback(feedback_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific feedback entry by ID.
    
    - **feedback_id**: The ID of the feedback entry
    
    Returns 404 if the feedback entry does not exist.
    """
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return feedback



@router.patch("/feedback/{feedback_id}", response_model=FeedbackResponse)
def update_feedback_status(
    feedback_id: int, 
    update: FeedbackUpdate, 
    db: Session = Depends(get_db)
):
    """
    Update the status of a feedback entry.
    
    - **feedback_id**: The ID of the feedback entry
    - **status**: New status (new, triaged, or resolved)
    
    Returns 404 if the feedback entry does not exist.
    """
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    
    feedback.status = update.status.value
    db.commit()
    db.refresh(feedback)
    return feedback
