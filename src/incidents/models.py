from sqlalchemy import Text, Enum
from sqlalchemy.orm import Mapped, mapped_column

from src.incidents.constants import StatusEnum, SourceEnum
from src.models import Base, TimestampMixin


class Incident(TimestampMixin, Base):
    __tablename__ = "incidents"

    description: Mapped[str] = mapped_column(Text, comment="Описание инцидента.")
    status: Mapped[StatusEnum] = mapped_column(
        Enum(StatusEnum, name="incident_status", create_constraint=True),
        default=StatusEnum.OPEN,
        comment="Статус инцидента.",
    )
    source: Mapped[SourceEnum] = mapped_column(
        Enum(SourceEnum, name="incident_source", create_constraint=True),
        comment="Источник.",
    )
