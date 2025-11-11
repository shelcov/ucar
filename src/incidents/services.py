from sqlalchemy.ext.asyncio import AsyncSession
from fastapi_pagination import Page

from src.incidents import crud
from src.incidents.schemas import (
    IncidentCreate,
    IncidentDetail,
    IncidentPartialUpdate,
    IncidentFilter,
)


class IncidentService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_incident(self, data: IncidentCreate) -> IncidentDetail:
        incident = await crud.create_incident(self.session, data)
        return IncidentDetail.model_validate(incident)

    async def get_incidents(
        self,
        filters: IncidentFilter,
    ) -> Page[IncidentDetail]:
        return await crud.get_incidents(self.session, filters)

    async def update_incident(
        self,
        incident_id: int,
        data: IncidentPartialUpdate,
    ) -> IncidentDetail:
        incident = await crud.update_incident(self.session, incident_id, data)
        return IncidentDetail.model_validate(incident)
