from app.repositories.event_repository import EventRepository
from app.schemas.event_schema import EventCreate


class EventService:
    def __init__(self, repo: EventRepository):
        self.repo = repo

    def create_event(self, data: EventCreate):
        if self.repo.get_by_name(data.name):
            raise ValueError("Event with this name already exists")
        return self.repo.save(data)

    def get_all_events(self):
        return self.repo.get_all()

    def get_event_by_id(self, event_id: int):
        event = self.repo.get_by_id(event_id)
        if not event:
            raise ValueError("Event not found")
        return event

    def get_events_by_location(self, location: str):
        return self.repo.get_by_location(location)
