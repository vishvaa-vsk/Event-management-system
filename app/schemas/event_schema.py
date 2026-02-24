from pydantic import BaseModel


class EventCreate(BaseModel):
    name: str
    location: str
    capacity: int


class EventResponse(EventCreate):
    id: int
