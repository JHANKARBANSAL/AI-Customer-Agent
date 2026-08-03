"""Pydantic schemas for ticket-related payloads."""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class TicketStatusSchema(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"


class TicketPrioritySchema(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class TicketBase(BaseModel):
    """Shared fields for ticket payloads."""

    title: str = Field(..., min_length=3, max_length=255)
    description: str = Field(..., min_length=5)
    status: TicketStatusSchema = TicketStatusSchema.OPEN
    priority: TicketPrioritySchema = TicketPrioritySchema.MEDIUM


class TicketCreate(TicketBase):
    """Input shape for creating a ticket."""

    reporter_id: int
    assignee_id: Optional[int] = None


class TicketRead(TicketBase):
    """Output shape for ticket data."""

    id: int
    reporter_id: int
    assignee_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
