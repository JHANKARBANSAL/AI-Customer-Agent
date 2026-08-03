"""Authentication dependencies for FastAPI.

This module exposes a reusable `get_current_user` dependency that validates JWTs
and returns the authenticated user for protected routes.
"""

from __future__ import annotations

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.connection import AsyncSessionFactory
from backend.models import User
from backend.repositories import UserRepository
from backend.utils.security import decode_access_token

security = HTTPBearer(auto_error=False)


async def get_db_session() -> AsyncSession:
    """Yield an async database session for dependency injection."""
    async with AsyncSessionFactory() as session:
        try:
            yield session
        finally:
            await session.close()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
    session: AsyncSession = Depends(get_db_session),
) -> User:
    """Resolve the authenticated user from a JWT bearer token."""
    if credentials is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authentication token")

    try:
        payload = decode_access_token(credentials.credentials)
    except Exception as exc:  # pragma: no cover - rely on runtime validation
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication token") from exc

    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication token")

    repository = UserRepository(session)
    user = await repository.get_by_id(int(user_id))
    if user is None or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")

    return user
