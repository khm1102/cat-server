"""add device cat feeding models

Revision ID: a4aeaa364070
Revises: d2a8b9c45e12
Create Date: 2026-01-22 02:55:48.073956

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = 'a4aeaa364070'
down_revision: Union[str, None] = 'd2a8b9c45e12'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
