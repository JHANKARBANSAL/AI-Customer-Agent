"""Database connection bootstrap.

This module centralizes SQLAlchemy setup so the rest of the backend can depend
on one reusable database engine/session factory.
"""

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine

from backend.config import get_settings

settings = get_settings()

engine: AsyncEngine = create_async_engine(
    settings.database_url,
    echo=settings.debug,
    future=True,
)

AsyncSessionFactory = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def get_db_session() -> AsyncSession:
    """Create a database session for dependency injection."""
    async with AsyncSessionFactory() as session:
        try:
            yield session
        finally:
            await session.close()
