"""Repository package for domain persistence abstractions."""

from .ticket_repository import TicketRepository
from .user_repository import UserRepository

__all__ = ["TicketRepository", "UserRepository"]
