"""Attendance and participation records."""

from __future__ import annotations

import uuid  # noqa: TC003
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin, unix_now
from app.models.enums import AttendanceStatus

if TYPE_CHECKING:
    from app.models.event import Event
    from app.models.user import User


class Attendance(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    """Attendance record for a member at an event."""

    __tablename__ = "attendance"
    __table_args__ = (UniqueConstraint("event_id", "user_id", name="uq_attendance_event_user"),)

    event_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("events.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=AttendanceStatus.ABSENT.value,
        index=True,
    )
    marked_by: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )
    marked_at: Mapped[int] = mapped_column(BigInteger, nullable=False, default=unix_now)

    event: Mapped[Event] = relationship(back_populates="attendances")
    user: Mapped[User] = relationship(back_populates="attendances", foreign_keys=[user_id])
    marker: Mapped[User | None] = relationship(foreign_keys=[marked_by])
