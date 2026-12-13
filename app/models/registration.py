"""Event registration model (sign-up, cancellation, waitlist)."""

from __future__ import annotations

import uuid  # noqa: TC003
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin, unix_now
from app.models.enums import RegistrationStatus

if TYPE_CHECKING:
    from app.models.event import Event
    from app.models.user import User


class EventRegistration(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    """Event sign-up, waitlist entry or cancellation."""

    __tablename__ = "event_registrations"
    __table_args__ = (UniqueConstraint("event_id", "user_id", name="uq_event_registration"),)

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
        default=RegistrationStatus.REGISTERED.value,
        index=True,
    )
    registered_at: Mapped[int] = mapped_column(BigInteger, nullable=False, default=unix_now)
    cancelled_at: Mapped[int | None] = mapped_column(BigInteger, nullable=True)

    event: Mapped[Event] = relationship(back_populates="registrations")
    user: Mapped[User] = relationship(back_populates="registrations", foreign_keys=[user_id])
