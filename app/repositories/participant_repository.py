from app.core.db import participants
from app.schemas.participant_schema import ParticipantCreate


class ParticipantRepository:
    def save(self, data: ParticipantCreate) -> dict:
        participant = {"id": len(participants) + 1, **data.model_dump()}
        participants.append(participant)
        return participant

    def get_by_id(self, participant_id: int) -> dict | None:
        return next((p for p in participants if p["id"] == participant_id), None)

    def get_by_email(self, email: str) -> dict | None:
        return next((p for p in participants if p["email"] == email), None)

    def get_by_event_id(self, event_id: int) -> list:
        return [p for p in participants if p["event_id"] == event_id]
