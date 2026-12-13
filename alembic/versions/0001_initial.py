"""Initial database migration.

Creates the full schema and seeds the base RBAC roles
(board, lead, member).

Revision ID: 0001_initial
Revises:
Create Date: 2026-12-13
"""

from __future__ import annotations

from typing import TYPE_CHECKING

# Importing the models package registers every table on Base.metadata.
import app.models  # noqa: F401
from app.db.base import Base

from alembic import op

if TYPE_CHECKING:
    from collections.abc import Sequence

revision: str = "0001_initial"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Create the schema and seed the base roles."""
    bind = op.get_bind()
    Base.metadata.create_all(bind=bind)

    op.execute(
        """
        INSERT INTO roles (id, name)
        VALUES
            (gen_random_uuid(), 'board'),
            (gen_random_uuid(), 'lead'),
            (gen_random_uuid(), 'member')
        ON CONFLICT (name) DO NOTHING;
        """,
    )


def downgrade() -> None:
    """Drop all tables."""
    bind = op.get_bind()
    Base.metadata.drop_all(bind=bind)
