"""add role relationship

Revision ID: a20b71ff4371
Revises: 7bbb9485a816
Create Date: 2026-01-09 12:04:13.387995

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a20b71ff4371'
down_revision: Union[str, Sequence[str], None] = '7bbb9485a816'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
