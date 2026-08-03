"""Pydantic schemas for knowledge document payloads."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class KnowledgeDocumentBase(BaseModel):
    """Shared fields for knowledge document payloads."""

    title: str = Field(..., min_length=1, max_length=255)
    content: str = Field(..., min_length=1)
    source: str | None = None


class KnowledgeDocumentCreate(KnowledgeDocumentBase):
    """Input shape for creating a knowledge document."""

    pass


class KnowledgeDocumentRead(KnowledgeDocumentBase):
    """Output shape for a knowledge document."""

    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
