"""Event model."""

from __future__ import annotations

import uuid  # noqa: TC003
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import EventStatus

if TYPE_CHECKING:
    from app.models.attendance import Attendance
    from app.models.registration import EventRegistration
    from app.models.user import User


class Event(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    """Club event with scheduling, capacity and registration details."""

    __tablename__ = "events"

    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    category: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    location: Mapped[str | None] = mapped_column(String(255), nullable=True)
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=EventStatus.DRAFT.value,
        index=True,
    )

    # Unix timestamps (seconds).
    start_at: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True)
    end_at: Mapped[int] = mapped_column(BigInteger, nullable=False)
    registration_deadline: Mapped[int | None] = mapped_column(BigInteger, nullable=True)

    # Null capacity means unlimited registrations.
    capacity: Mapped[int | None] = mapped_column(Integer, nullable=True)

    created_by: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    creator: Mapped[User] = relationship(back_populates="created_events", foreign_keys=[created_by])
    registrations: Mapped[list[EventRegistration]] = relationship(
        back_populates="event",
        cascade="all, delete-orphan",
    )
    attendances: Mapped[list[Attendance]] = relationship(
        back_populates="event",
        cascade="all, delete-orphan",
    )
