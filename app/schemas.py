from pydantic import BaseModel
from datetime import datetime

class EventCreate(BaseModel):
    event_type: str
    user_id: str


class EventResponse(EventCreate):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True  # Python 3.13 / Pydantic v2
