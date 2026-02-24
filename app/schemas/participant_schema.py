from pydantic import BaseModel, EmailStr


class ParticipantCreate(BaseModel):
    name: str
    email: EmailStr
    event_id: int


class ParticipantResponse(ParticipantCreate):
    id: int
