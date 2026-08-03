"""Authentication routes for signup and login.

These routes are intentionally thin and delegate the actual workflow to the
AuthService layer. This keeps controllers simple and follows the Service Layer
pattern.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.connection import AsyncSessionFactory
from backend.schemas.auth import LoginRequest, SignupRequest, TokenResponse, UserResponse
from backend.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


async def get_session() -> AsyncSession:
    """Yield an async database session for route handlers."""
    async with AsyncSessionFactory() as session:
        try:
            yield session
        finally:
            await session.close()


@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def signup(payload: SignupRequest, session: AsyncSession = Depends(get_session)) -> UserResponse:
    """Create a new user account."""
    service = AuthService(session)
    try:
        user, _ = await service.signup(payload.email, payload.password, payload.full_name)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

    return UserResponse(
        id=user.id,
        email=user.email,
        full_name=user.full_name,
        role=user.role.value,
        is_active=user.is_active,
        created_at=user.created_at,
        updated_at=user.updated_at,
    )


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest, session: AsyncSession = Depends(get_session)) -> TokenResponse:
    """Authenticate a user and issue a JWT access token."""
    service = AuthService(session)
    user, token = await service.login(payload.email, payload.password)
    if user is None or token is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    return TokenResponse(access_token=token)
