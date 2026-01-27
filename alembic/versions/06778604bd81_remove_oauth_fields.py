"""remove_oauth_fields

Revision ID: 06778604bd81
Revises: 9b5cc5ddbb42
Create Date: 2026-01-21 20:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = '06778604bd81'
down_revision: Union[str, None] = '9b5cc5ddbb42'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_index('ix_oauth_provider_id', table_name='users')
    op.drop_constraint('uix_oauth_provider_id', 'users', type_='unique')
    
    op.drop_column('users', 'oauth_id')
    op.drop_column('users', 'oauth_provider')


def downgrade() -> None:
    op.add_column('users', sa.Column('oauth_provider', sa.String(length=20), nullable=True))
    op.add_column('users', sa.Column('oauth_id', sa.String(length=255), nullable=True))
    
    op.create_index('ix_oauth_provider_id', 'users', ['oauth_provider', 'oauth_id'])
    op.create_unique_constraint('uix_oauth_provider_id', 'users', ['oauth_provider', 'oauth_id'])
