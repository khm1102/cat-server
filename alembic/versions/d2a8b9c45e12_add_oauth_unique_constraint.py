"""add_oauth_unique_constraint

Revision ID: d2a8b9c45e12
Revises: c1c83ff621fe
Create Date: 2026-01-21 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op

revision: str = 'd2a8b9c45e12'
down_revision: Union[str, None] = 'c1c83ff621fe'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_unique_constraint(
        'uix_oauth_provider_id',
        'users',
        ['oauth_provider', 'oauth_id']
    )
    op.create_index(
        'ix_oauth_provider_id',
        'users',
        ['oauth_provider', 'oauth_id']
    )


def downgrade() -> None:
    op.drop_index('ix_oauth_provider_id', table_name='users')
    op.drop_constraint('uix_oauth_provider_id', 'users', type_='unique')
