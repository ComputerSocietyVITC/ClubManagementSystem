"""Activity log entries for auditing important actions."""

from __future__ import annotations

import uuid  # noqa: TC003
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, UUIDPrimaryKeyMixin, unix_now

if TYPE_CHECKING:
    from app.models.user import User


class ActivityLog(Base, UUIDPrimaryKeyMixin):
    """Audit log entry recording an action on an entity."""

    __tablename__ = "activity_logs"

    user_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    action: Mapped[str] = mapped_column(String(100), nullable=False)
    entity: Mapped[str] = mapped_column(String(100), nullable=False)
    entity_id: Mapped[uuid.UUID] = mapped_column(nullable=False, index=True)
    created_at: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        default=unix_now,
        index=True,
    )

    user: Mapped[User | None] = relationship(back_populates="activity_logs")
