"""Authentication service placeholder.

This module centralizes the auth workflow at the service layer while keeping
router code thin. It exposes reusable operations for signup and login without
mixing persistence concerns into the API layer.
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from backend.models import User, UserRole
from backend.repositories import UserRepository
from backend.utils.security import create_access_token, hash_password, verify_password


class AuthService:
    """Service for user sign-up and sign-in flows."""

    def __init__(self, session: AsyncSession) -> None:
        self._repository = UserRepository(session)

    async def signup(self, email: str, password: str, full_name: str) -> tuple[User, str]:
        """Create a new user account and return the user plus JWT."""
        existing_user = await self._repository.get_by_email(email)
        if existing_user is not None:
            raise ValueError("Email already registered")

        user = User(
            email=email,
            full_name=full_name,
            role=UserRole.CUSTOMER,
            is_active=True,
        )
        user.hashed_password = hash_password(password)
        created_user = await self._repository.add(user)
        token = create_access_token(str(created_user.id), created_user.role.value)
        return created_user, token

    async def login(self, email: str, password: str) -> tuple[Optional[User], Optional[str]]:
        """Authenticate a user and return a user plus JWT when credentials are valid."""
        user = await self._repository.get_by_email(email)
        if user is None:
            return None, None
        if not verify_password(password, user.hashed_password):
            return None, None

        token = create_access_token(str(user.id), user.role.value)
        return user, token
