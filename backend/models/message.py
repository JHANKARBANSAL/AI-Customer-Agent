"""Message model for SupportIQ Enterprise.

Messages store the conversation history between the customer, support engineer,
and future AI assistant actions. They provide the context needed for ticket
summaries and support workflows.
"""

from __future__ import annotations

import enum
from typing import Optional

from sqlalchemy import Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin


class MessageRole(str, enum.Enum):
    """The role of the author of a message."""

    CUSTOMER = "customer"
    SUPPORT_ENGINEER = "support_engineer"
    AI = "ai"


class Message(Base, TimestampMixin):
    """Represents a message in a ticket conversation."""

    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    ticket_id: Mapped[int] = mapped_column(ForeignKey("tickets.id"), nullable=False, index=True)
    author_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id"), nullable=True, index=True)
    role: Mapped[MessageRole] = mapped_column(Enum(MessageRole), nullable=False, default=MessageRole.CUSTOMER)
    content: Mapped[str] = mapped_column(Text, nullable=False)

    ticket: Mapped["Ticket"] = relationship("Ticket", back_populates="messages")
    author: Mapped[Optional["User"]] = relationship("User", back_populates="messages")

    def __repr__(self) -> str:
        return f"Message(id={self.id!r}, role={self.role.value!r})"
