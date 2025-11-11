from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from fastapi_pagination.ext.sqlalchemy import paginate

from src.incidents.models import Incident
from src.incidents.schemas import IncidentCreate, IncidentPartialUpdate, IncidentFilter


async def create_incident(session: AsyncSession, data: IncidentCreate):
    incident = Incident(description=data.description, source=data.source)
    session.add(incident)
    await session.commit()
    await session.refresh(incident)
    return incident


async def get_incidents(
    session: AsyncSession,
    filters: IncidentFilter,
):
    stmt = select(Incident)
    if filters.status:
        stmt = stmt.where(Incident.status == filters.status.value)
    if filters.source:
        stmt = stmt.where(Incident.source == filters.source.value)
    return await paginate(session, stmt)


async def update_incident(
    session: AsyncSession, incident_id: int, new_status: IncidentPartialUpdate
):
    stmt = select(Incident).where(Incident.id == incident_id)
    result = await session.execute(stmt)
    incident = result.scalar_one_or_none()

    if not incident:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Incident not found")

    incident.status = new_status.status
    await session.commit()
    await session.refresh(incident)
    return incident
