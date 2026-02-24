from fastapi import APIRouter, Depends, HTTPException
from app.schemas.event_schema import EventCreate, EventResponse
from app.services.event_service import EventService
from app.dependencies.service_dependency import get_event_service

router = APIRouter(prefix="/events", tags=["Events"])


@router.post("/", response_model=EventResponse)
def create_event(data: EventCreate, service: EventService = Depends(get_event_service)):
    try:
        return service.create_event(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=list[EventResponse])
def list_events(location: str | None = None, service: EventService = Depends(get_event_service)):
    if location:
        return service.get_events_by_location(location)
    return service.get_all_events()


@router.get("/{event_id}", response_model=EventResponse)
def get_event(event_id: int, service: EventService = Depends(get_event_service)):
    try:
        return service.get_event_by_id(event_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
