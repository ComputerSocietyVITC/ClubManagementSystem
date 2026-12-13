"""Enumerations used by the data model."""

from __future__ import annotations

from enum import StrEnum


class RoleEnum(StrEnum):
    """Roles available to club members."""

    BOARD = "board"
    LEAD = "lead"
    MEMBER = "member"


# A role grants itself and every role below it in the hierarchy.
ROLE_GRANTS: dict[str, set[str]] = {
    RoleEnum.BOARD.value: {
        RoleEnum.BOARD.value,
        RoleEnum.LEAD.value,
        RoleEnum.MEMBER.value,
    },
    RoleEnum.LEAD.value: {RoleEnum.LEAD.value, RoleEnum.MEMBER.value},
    RoleEnum.MEMBER.value: {RoleEnum.MEMBER.value},
}


class UserStatus(StrEnum):
    """Lifecycle status of a user account."""

    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"


class EventStatus(StrEnum):
    """Lifecycle status of an event."""

    DRAFT = "draft"
    PUBLISHED = "published"
    ONGOING = "ongoing"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class RegistrationStatus(StrEnum):
    """Status of a member's event registration."""

    REGISTERED = "registered"
    WAITLISTED = "waitlisted"
    CANCELLED = "cancelled"


class AttendanceStatus(StrEnum):
    """Attendance outcome for a member at an event."""

    PRESENT = "present"
    ABSENT = "absent"
    LATE = "late"
    EXCUSED = "excused"


class AnnouncementAudience(StrEnum):
    """Audience that an announcement targets."""

    ALL = "all"
    BOARD = "board"
    LEAD = "lead"
    MEMBER = "member"


class AnnouncementPriority(StrEnum):
    """Priority level of an announcement."""

    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"
