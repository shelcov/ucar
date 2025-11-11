from fastapi import APIRouter, Depends
from fastapi_pagination import Page
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_session
from src.incidents.services import IncidentService
from src.incidents.schemas import (
    IncidentPartialUpdate,
    IncidentDetail,
    IncidentCreate,
    IncidentFilter,
)


router = APIRouter()


def get_incident_service(
    session: AsyncSession = Depends(get_session),
) -> IncidentService:
    return IncidentService(session)


@router.post("/incidents", response_model=IncidentDetail)
async def create_incident(
    data: IncidentCreate,
    service: IncidentService = Depends(get_incident_service),
):
    return await service.create_incident(data)


@router.get("/incidents", response_model=Page[IncidentDetail])
async def list_incidents(
    filters: IncidentFilter = Depends(),
    service: IncidentService = Depends(get_incident_service),
):
    return await service.get_incidents(filters)


@router.patch("/incidents/{incident_id}", response_model=IncidentDetail)
async def update_incident_status(
    incident_id: int,
    data: IncidentPartialUpdate,
    service: IncidentService = Depends(get_incident_service),
):
    return await service.update_incident(incident_id, data)
