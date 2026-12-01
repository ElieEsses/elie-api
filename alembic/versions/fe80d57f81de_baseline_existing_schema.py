"""Baseline existing schema

Revision ID: fe80d57f81de
Revises:
Create Date: 2026-12-01 17:29:45.911246

"""

from typing import Sequence, Union

# revision identifiers, used by Alembic.
revision: str = "fe80d57f81de"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
