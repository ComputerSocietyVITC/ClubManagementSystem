"""User account and profile model."""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import ROLE_GRANTS, UserStatus
from app.models.role import user_roles

if TYPE_CHECKING:
    from app.models.activity_log import ActivityLog
    from app.models.announcement import Announcement
    from app.models.attendance import Attendance
    from app.models.event import Event
    from app.models.invite import Invite
    from app.models.notification import Notification
    from app.models.refresh_token import RefreshToken
    from app.models.registration import EventRegistration
    from app.models.role import Role


class User(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    """Club member account and profile."""

    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=UserStatus.ACTIVE.value,
        index=True,
    )

    # Profile
    reg_number: Mapped[str | None] = mapped_column(String(50), nullable=True)
    phone_number: Mapped[str | None] = mapped_column(String(20), nullable=True)
    department: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    year: Mapped[int | None] = mapped_column(nullable=True)
    bio: Mapped[str | None] = mapped_column(Text, nullable=True)
    avatar_url: Mapped[str | None] = mapped_column(String(500), nullable=True)

    roles: Mapped[list[Role]] = relationship(
        secondary=user_roles,
        back_populates="users",
        lazy="selectin",
    )

    refresh_tokens: Mapped[list[RefreshToken]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )
    notifications: Mapped[list[Notification]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )
    registrations: Mapped[list[EventRegistration]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
        foreign_keys="EventRegistration.user_id",
    )
    attendances: Mapped[list[Attendance]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
        foreign_keys="Attendance.user_id",
    )
    created_events: Mapped[list[Event]] = relationship(
        back_populates="creator",
        foreign_keys="Event.created_by",
    )
    created_announcements: Mapped[list[Announcement]] = relationship(
        back_populates="creator",
        foreign_keys="Announcement.created_by",
    )
    created_invites: Mapped[list[Invite]] = relationship(
        back_populates="creator",
        foreign_keys="Invite.created_by",
    )
    activity_logs: Mapped[list[ActivityLog]] = relationship(back_populates="user")

    @property
    def role_names(self) -> set[str]:
        """Return the names of the roles assigned to the user."""
        return {role.name for role in self.roles}

    def has_role(self, required_role: str) -> bool:
        """Return whether any assigned role grants ``required_role``."""
        return any(required_role in ROLE_GRANTS.get(role, set()) for role in self.role_names)

    def has_any_role(self, *required_roles: str) -> bool:
        """Return whether any assigned role grants one of ``required_roles``."""
        return any(self.has_role(role) for role in required_roles)

    @property
    def is_board(self) -> bool:
        """Return whether the user has board-level access."""
        return self.has_role("board")

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"<User {self.email}>"
