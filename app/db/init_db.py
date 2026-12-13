"""Database bootstrap for local development.

Creates tables from the SQLAlchemy metadata and seeds the base roles.
In production this is handled by Alembic instead.
"""

from __future__ import annotations

from sqlalchemy import select

# Importing the models package registers every table on Base.metadata.
import app.models  # noqa: F401
from app.core.logging import get_logger
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models.enums import RoleEnum
from app.models.role import Role

logger = get_logger(__name__)


def seed_roles() -> None:
    """Create the base RBAC roles if they do not exist."""
    with SessionLocal() as db:
        existing = {role.name for role in db.scalars(select(Role)).all()}
        changed = False
        for role in RoleEnum:
            if role.value not in existing:
                db.add(Role(name=role.value))
                changed = True
        if changed:
            db.commit()
            logger.info("Seeded RBAC roles: %s", ", ".join(r.value for r in RoleEnum))


def init_db() -> None:
    """Create all tables and seed the initial data."""
    Base.metadata.create_all(bind=engine)
    seed_roles()
