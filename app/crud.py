from sqlalchemy.orm import Session
from app import models, schemas

def create_event(db: Session, event: schemas.EventCreate):
    db_event = models.Event(
        event_type=event.event_type,
        user_id=event.user_id
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event


def get_event_count(db: Session, event_type: str) -> int:
    return (
        db.query(models.Event)
        .filter(models.Event.event_type == event_type)
        .count()
    )
