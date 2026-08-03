"""Repository for user persistence.

This repository encapsulates SQLAlchemy access for the User domain entity.
It keeps persistence logic out of routers and services and follows the
Repository Pattern so the rest of the application depends on an abstraction
rather than the ORM directly.
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models import User


class UserRepository:
    """Persistence abstraction for user-related operations."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, user: User) -> User:
        """Persist a new user and return it."""
        self._session.add(user)
        await self._session.commit()
        await self._session.refresh(user)
        return user

    async def get_by_id(self, user_id: int) -> Optional[User]:
        """Retrieve a user by primary key."""
        result = await self._session.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> Optional[User]:
        """Retrieve a user by email address."""
        result = await self._session.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()
