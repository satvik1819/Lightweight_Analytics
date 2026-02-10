from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.crud import get_event_count

router = APIRouter(prefix="/analytics", tags=["Analytics"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/count/{event_type}")
def event_count(event_type: str, db: Session = Depends(get_db)):
    return {
        "event_type": event_type,
        "count": get_event_count(db, event_type)
    }
