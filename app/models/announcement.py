"""Club announcements."""

from __future__ import annotations

import uuid  # noqa: TC003
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin, unix_now
from app.models.enums import AnnouncementAudience, AnnouncementPriority

if TYPE_CHECKING:
    from app.models.user import User


class Announcement(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    """Club announcement targeted at an audience."""

    __tablename__ = "announcements"

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    audience: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=AnnouncementAudience.ALL.value,
        index=True,
    )
    priority: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=AnnouncementPriority.NORMAL.value,
    )
    published_at: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        default=unix_now,
        index=True,
    )
    expires_at: Mapped[int | None] = mapped_column(BigInteger, nullable=True)

    created_by: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )

    creator: Mapped[User] = relationship(
        back_populates="created_announcements",
        foreign_keys=[created_by],
    )
