"""Pydantic schemas for authentication flows.

These schemas define the request and response contracts for signup and login.
They are separate from ORM models so the API can remain stable even if the
persistence layer changes.
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class SignupRequest(BaseModel):
    """Request payload for creating a new user account."""

    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128)
    full_name: str = Field(..., min_length=2, max_length=255)


class LoginRequest(BaseModel):
    """Request payload for user login."""

    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128)


class TokenPayload(BaseModel):
    """Internal JWT payload representation."""

    sub: str
    role: str
    exp: int


class TokenResponse(BaseModel):
    """Response containing an access token and the token type."""

    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    """Public user profile returned to clients."""

    id: int
    email: EmailStr
    full_name: str
    role: str
    is_active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
