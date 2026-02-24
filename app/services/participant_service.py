from app.repositories.participant_repository import ParticipantRepository
from app.repositories.event_repository import EventRepository
from app.schemas.participant_schema import ParticipantCreate


class ParticipantService:
    def __init__(self, participant_repo: ParticipantRepository, event_repo: EventRepository):
        self.participant_repo = participant_repo
        self.event_repo = event_repo

    def register_participant(self, data: ParticipantCreate):
        event = self.event_repo.get_by_id(data.event_id)
        if not event:
            raise ValueError("Event not found")

        registered = self.participant_repo.get_by_event_id(data.event_id)
        if len(registered) >= event["capacity"]:
            raise ValueError("Event has reached full capacity")

        if self.participant_repo.get_by_email(data.email):
            raise ValueError("Participant with this email already exists")

        return self.participant_repo.save(data)

    def get_participant_by_id(self, participant_id: int):
        participant = self.participant_repo.get_by_id(participant_id)
        if not participant:
            raise ValueError("Participant not found")
        return participant
