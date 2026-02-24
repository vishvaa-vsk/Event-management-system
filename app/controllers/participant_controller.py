from fastapi import APIRouter, Depends, HTTPException
from app.schemas.participant_schema import ParticipantCreate, ParticipantResponse
from app.services.participant_service import ParticipantService
from app.dependencies.service_dependency import get_participant_service

router = APIRouter(prefix="/participants", tags=["Participants"])


@router.post("/", response_model=ParticipantResponse)
def register_participant(data: ParticipantCreate, service: ParticipantService = Depends(get_participant_service)):
    try:
        return service.register_participant(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{participant_id}", response_model=ParticipantResponse)
def get_participant(participant_id: int, service: ParticipantService = Depends(get_participant_service)):
    try:
        return service.get_participant_by_id(participant_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
