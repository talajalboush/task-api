from datetime import datetime
from pydantic import BaseModel, Field
from enum import Enum


class RiskStatusEnum(str, Enum):
    open = "open"
    mitigated = "mitigated"
    closed = "closed"


class RiskCreate(BaseModel):
    project_id: int
    title: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=1000)


class RiskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: RiskStatusEnum | None = None


class RiskResponse(BaseModel):
    id: int
    project_id: int
    title: str
    description: str | None
    status: RiskStatusEnum
    created_at: datetime

    class Config:
        from_attributes = True
