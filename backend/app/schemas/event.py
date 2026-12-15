from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EventBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    venue: str = Field(..., min_length=1, max_length=150)
    event_date: datetime
    expected_attendance: int = Field(default=0, ge=0)
    impact_multiplier: float = Field(default=1.0, gt=0.0)


class EventCreate(EventBase):
    pass


class EventUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=150)
    venue: str | None = Field(default=None, min_length=1, max_length=150)
    event_date: datetime | None = None
    expected_attendance: int | None = Field(default=None, ge=0)
    impact_multiplier: float | None = Field(default=None, gt=0.0)


class EventRead(EventBase):
    model_config = ConfigDict(from_attributes=True)

    id: int