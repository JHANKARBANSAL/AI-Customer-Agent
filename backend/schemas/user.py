"""Pydantic schemas for user-related payloads.

These schemas are intentionally separate from SQLAlchemy models so the API can
expose a stable contract without coupling itself to the persistence layer.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from pydantic import BaseModel, EmailStr, Field


class UserRoleSchema(str, Enum):
    """Role values exposed to API clients."""

    CUSTOMER = "customer"
    SUPPORT_ENGINEER = "support_engineer"
    ADMIN = "admin"


class UserBase(BaseModel):
    """Shared fields for user payloads."""

    email: EmailStr
    full_name: str = Field(..., min_length=2, max_length=255)
    role: UserRoleSchema = UserRoleSchema.CUSTOMER


class UserCreate(UserBase):
    """Input shape for creating a user."""

    pass


class UserRead(UserBase):
    """Output shape for user data."""

    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
