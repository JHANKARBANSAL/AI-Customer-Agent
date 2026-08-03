"""Pydantic schemas for message-related payloads."""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class MessageRoleSchema(str, Enum):
    CUSTOMER = "customer"
    SUPPORT_ENGINEER = "support_engineer"
    AI = "ai"


class MessageBase(BaseModel):
    """Shared fields for message payloads."""

    content: str = Field(..., min_length=1)
    role: MessageRoleSchema = MessageRoleSchema.CUSTOMER


class MessageCreate(MessageBase):
    """Input shape for creating a message."""

    ticket_id: int
    author_id: Optional[int] = None


class MessageRead(MessageBase):
    """Output shape for message data."""

    id: int
    ticket_id: int
    author_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
