"""Ticket model for SupportIQ Enterprise.

Tickets are the primary domain entity in the support workflow. They represent
customer issues, their status, priority, and the human/AI collaboration around
resolving them.
"""

from __future__ import annotations

import enum
from typing import List, Optional

from sqlalchemy import CheckConstraint, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin


class TicketStatus(str, enum.Enum):
    """Lifecycle state of a support ticket."""

    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"


class TicketPriority(str, enum.Enum):
    """Priority level assigned to a ticket."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Ticket(Base, TimestampMixin):
    """Represents a support ticket created by a customer and managed by a support engineer."""

    __tablename__ = "tickets"
    __table_args__ = (
        CheckConstraint("length(title) >= 3", name="ck_ticket_title_min_length"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[TicketStatus] = mapped_column(Enum(TicketStatus), default=TicketStatus.OPEN, nullable=False, index=True)
    priority: Mapped[TicketPriority] = mapped_column(Enum(TicketPriority), default=TicketPriority.MEDIUM, nullable=False)

    reporter_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)
    assignee_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id"), nullable=True, index=True)

    reporter: Mapped["User"] = relationship(
        "User",
        back_populates="reported_tickets",
        foreign_keys=[reporter_id],
    )
    assignee: Mapped[Optional["User"]] = relationship(
        "User",
        back_populates="assigned_tickets",
        foreign_keys=[assignee_id],
    )
    messages: Mapped[List["Message"]] = relationship(
        "Message",
        back_populates="ticket",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"Ticket(id={self.id!r}, title={self.title!r}, status={self.status.value!r})"
