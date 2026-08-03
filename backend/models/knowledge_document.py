"""Knowledge document model for SupportIQ Enterprise.

Knowledge documents are the company information sources used for retrieval and
grounded AI responses. They are intentionally separate from tickets and
messages so the system can index and retrieve company context independently.
"""

from __future__ import annotations

from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base, TimestampMixin


class KnowledgeDocument(Base, TimestampMixin):
    """Represents a document stored in the knowledge base."""

    __tablename__ = "knowledge_documents"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    source: Mapped[str] = mapped_column(Text, nullable=True)

    def __repr__(self) -> str:
        return f"KnowledgeDocument(id={self.id!r}, title={self.title!r})"
