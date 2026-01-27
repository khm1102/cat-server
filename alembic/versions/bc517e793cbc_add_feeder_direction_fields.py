"""add_feeder_direction_fields

Revision ID: bc517e793cbc
Revises: 06778604bd81
Create Date: 2026-01-21 21:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = 'bc517e793cbc'
down_revision: Union[str, None] = '06778604bd81'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('devices', sa.Column('feeder_direction', sa.Integer(), nullable=True))
    
    op.add_column('cats', sa.Column('feeder_direction', sa.Integer(), nullable=True))


def downgrade() -> None:
    op.drop_column('cats', 'feeder_direction')
    
    op.drop_column('devices', 'feeder_direction')
