from typing import Optional

from pydantic import BaseModel, field_validator
from datetime import datetime

from src.incidents.constants import StatusEnum, SourceEnum


class IncidentCreate(BaseModel):
    description: str
    source: SourceEnum


class IncidentPartialUpdate(BaseModel):
    status: StatusEnum


class IncidentDetail(BaseModel):
    id: int
    description: str
    status: StatusEnum
    source: SourceEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class IncidentFilter(BaseModel):
    status: Optional[StatusEnum] = None
    source: Optional[SourceEnum] = None
