"""add new coloumn

Revision ID: 367d1e0ffd38
Revises: e631d9366b4c
Create Date: 2026-05-24 06:54:59.062144

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '367d1e0ffd38'
down_revision: Union[str, Sequence[str], None] = 'e631d9366b4c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts',sa.Column('content',sa.String(), nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts','content')
    pass
