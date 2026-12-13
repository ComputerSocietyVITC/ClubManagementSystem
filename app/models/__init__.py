"""Models package. Importing this module registers every table on the metadata."""

from app.models.activity_log import ActivityLog
from app.models.announcement import Announcement
from app.models.attendance import Attendance
from app.models.event import Event
from app.models.invite import Invite
from app.models.notification import Notification
from app.models.refresh_token import RefreshToken
from app.models.registration import EventRegistration
from app.models.role import Role, user_roles
from app.models.user import User

__all__ = [
    "ActivityLog",
    "Announcement",
    "Attendance",
    "Event",
    "EventRegistration",
    "Invite",
    "Notification",
    "RefreshToken",
    "Role",
    "User",
    "user_roles",
]
