"""Repository for ticket persistence.

The TicketRepository isolates SQLAlchemy queries for tickets so the application
can evolve without scattering persistence logic across the codebase.
"""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models import Ticket


class TicketRepository:
    """Persistence abstraction for ticket-related operations."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, ticket: Ticket) -> Ticket:
        """Persist a new ticket and refresh it from the database."""
        self._session.add(ticket)
        await self._session.commit()
        await self._session.refresh(ticket)
        return ticket

    async def get_by_id(self, ticket_id: int) -> Optional[Ticket]:
        """Retrieve one ticket by primary key."""
        result = await self._session.execute(select(Ticket).where(Ticket.id == ticket_id))
        return result.scalar_one_or_none()

    async def list_all(self) -> List[Ticket]:
        """Return all tickets in the database."""
        result = await self._session.execute(select(Ticket))
        return list(result.scalars().all())
