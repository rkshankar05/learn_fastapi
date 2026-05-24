"""add forgin key

Revision ID: 61d7868f1053
Revises: efb9671eec1e
Create Date: 2026-05-24 08:45:30.796256

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '61d7868f1053'
down_revision: Union[str, Sequence[str], None] = 'efb9671eec1e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts',sa.Column('user_id',sa.Integer(),nullable=False))
    op.create_foreign_key('post_user_fkey',source_table='posts',referent_table="users",local_cols=['user_id'],remote_cols=['id'],ondelete="CASCADE")
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('post_user_fkey',table_name="posts")
    op.drop_column("posts","user_id")
    pass
