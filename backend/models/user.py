"""User model for SupportIQ Enterprise.

The user table represents the people who interact with the platform. It is the
root entity for ticket ownership and message authorship. Keeping this model
separate from the API layer follows the Clean Architecture boundary between
persistence and transport concerns.
"""

from __future__ import annotations

import enum
from typing import List

from sqlalchemy import Boolean, Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin


class UserRole(str, enum.Enum):
    """The role of a platform user."""

    CUSTOMER = "customer"
    SUPPORT_ENGINEER = "support_engineer"
    ADMIN = "admin"


class User(Base, TimestampMixin):
    """Represents a platform user such as a customer, support engineer, or admin."""

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), nullable=False, default=UserRole.CUSTOMER)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    reported_tickets: Mapped[List["Ticket"]] = relationship(
        "Ticket",
        back_populates="reporter",
        foreign_keys="Ticket.reporter_id",
        cascade="save-update, merge",
    )
    assigned_tickets: Mapped[List["Ticket"]] = relationship(
        "Ticket",
        back_populates="assignee",
        foreign_keys="Ticket.assignee_id",
        cascade="save-update, merge",
    )
    messages: Mapped[List["Message"]] = relationship(
        "Message",
        back_populates="author",
        cascade="save-update, merge",
    )

    def __repr__(self) -> str:
        return f"User(id={self.id!r}, email={self.email!r}, role={self.role.value!r})"
