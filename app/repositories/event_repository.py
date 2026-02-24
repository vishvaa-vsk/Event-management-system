from app.core.db import events
from app.schemas.event_schema import EventCreate


class EventRepository:
    def save(self, data: EventCreate) -> dict:
        event = {"id": len(events) + 1, **data.model_dump()}
        events.append(event)
        return event

    def get_all(self) -> list:
        return events

    def get_by_id(self, event_id: int) -> dict | None:
        return next((e for e in events if e["id"] == event_id), None)

    def get_by_name(self, name: str) -> dict | None:
        return next((e for e in events if e["name"] == name), None)

    def get_by_location(self, location: str) -> list:
        return [e for e in events if e["location"].lower() == location.lower()]
