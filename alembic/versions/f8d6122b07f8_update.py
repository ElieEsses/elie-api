"""Update

Revision ID: f8d6122b07f8
Revises: 2fbb88e6867b
Create Date: 2026-12-07 15:38:36.133910

"""

from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "f8d6122b07f8"
down_revision: Union[str, Sequence[str], None] = "2fbb88e6867b"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.rename_table("libraries", "library_entries")


def downgrade() -> None:
    op.rename_table("library_entries", "libraries")
