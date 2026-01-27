"""add device cat feeding model

Revision ID: 7014c3b4e1da
Revises: a4aeaa364070
Create Date: 2026-01-22 02:56:49.800033

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '7014c3b4e1da'
down_revision: Union[str, None] = 'a4aeaa364070'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
