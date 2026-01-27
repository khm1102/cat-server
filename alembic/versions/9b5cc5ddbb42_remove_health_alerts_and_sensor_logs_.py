"""Remove health_alerts and sensor_logs tables, remove device fields

Revision ID: 9b5cc5ddbb42
Revises: 7014c3b4e1da
Create Date: 2026-01-22 04:47:01.446978

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

revision: str = '9b5cc5ddbb42'
down_revision: Union[str, None] = '7014c3b4e1da'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_constraint('sensor_logs_ibfk_1', 'sensor_logs', type_='foreignkey')
    op.drop_constraint('sensor_logs_ibfk_2', 'sensor_logs', type_='foreignkey')
    op.drop_constraint('health_alerts_ibfk_1', 'health_alerts', type_='foreignkey')
    op.drop_constraint('health_alerts_ibfk_2', 'health_alerts', type_='foreignkey')
    
    op.drop_index(op.f('ix_sensor_logs_cat_id'), table_name='sensor_logs')
    op.drop_index(op.f('ix_sensor_logs_device_id'), table_name='sensor_logs')
    op.drop_index(op.f('ix_sensor_logs_id'), table_name='sensor_logs')
    op.drop_index(op.f('ix_sensor_logs_timestamp'), table_name='sensor_logs')
    op.drop_index(op.f('ix_health_alerts_cat_id'), table_name='health_alerts')
    op.drop_index(op.f('ix_health_alerts_created_at'), table_name='health_alerts')
    op.drop_index(op.f('ix_health_alerts_id'), table_name='health_alerts')
    op.drop_index(op.f('ix_health_alerts_user_id'), table_name='health_alerts')
    
    op.drop_table('sensor_logs')
    op.drop_table('health_alerts')
    
    op.drop_column('devices', 'feed_remaining_percent')
    op.drop_column('devices', 'firmware_version')
    op.drop_column('devices', 'room_temperature')


def downgrade() -> None:
    op.add_column('devices', sa.Column('room_temperature', mysql.FLOAT(), nullable=True))
    op.add_column('devices', sa.Column('firmware_version', mysql.VARCHAR(length=50), nullable=True))
    op.add_column('devices', sa.Column('feed_remaining_percent', mysql.INTEGER(), autoincrement=False, nullable=False))
    op.create_table('health_alerts',
    sa.Column('id', mysql.INTEGER(), autoincrement=True, nullable=False),
    sa.Column('user_id', mysql.INTEGER(), autoincrement=False, nullable=False),
    sa.Column('cat_id', mysql.INTEGER(), autoincrement=False, nullable=True),
    sa.Column('message', mysql.TEXT(), nullable=False),
    sa.Column('severity', mysql.VARCHAR(length=10), nullable=False),
    sa.Column('alert_type', mysql.VARCHAR(length=30), nullable=False),
    sa.Column('is_read', mysql.TINYINT(display_width=1), autoincrement=False, nullable=False),
    sa.Column('created_at', mysql.DATETIME(), nullable=False),
    sa.ForeignKeyConstraint(['cat_id'], ['cats.id'], name=op.f('health_alerts_ibfk_2')),
    sa.ForeignKeyConstraint(['user_id'], ['users.id'], name=op.f('health_alerts_ibfk_1')),
    sa.PrimaryKeyConstraint('id'),
    mysql_collate='utf8mb4_0900_ai_ci',
    mysql_default_charset='utf8mb4',
    mysql_engine='InnoDB'
    )
    op.create_index(op.f('ix_health_alerts_user_id'), 'health_alerts', ['user_id'], unique=False)
    op.create_index(op.f('ix_health_alerts_id'), 'health_alerts', ['id'], unique=False)
    op.create_index(op.f('ix_health_alerts_created_at'), 'health_alerts', ['created_at'], unique=False)
    op.create_index(op.f('ix_health_alerts_cat_id'), 'health_alerts', ['cat_id'], unique=False)
    op.create_table('sensor_logs',
    sa.Column('id', mysql.INTEGER(), autoincrement=True, nullable=False),
    sa.Column('cat_id', mysql.INTEGER(), autoincrement=False, nullable=True),
    sa.Column('device_id', mysql.INTEGER(), autoincrement=False, nullable=False),
    sa.Column('sensor_type', mysql.VARCHAR(length=20), nullable=False),
    sa.Column('value', mysql.FLOAT(), nullable=False),
    sa.Column('unit', mysql.VARCHAR(length=10), nullable=False),
    sa.Column('timestamp', mysql.DATETIME(), nullable=False),
    sa.Column('created_at', mysql.DATETIME(), nullable=False),
    sa.ForeignKeyConstraint(['cat_id'], ['cats.id'], name=op.f('sensor_logs_ibfk_1')),
    sa.ForeignKeyConstraint(['device_id'], ['devices.id'], name=op.f('sensor_logs_ibfk_2')),
    sa.PrimaryKeyConstraint('id'),
    mysql_collate='utf8mb4_0900_ai_ci',
    mysql_default_charset='utf8mb4',
    mysql_engine='InnoDB'
    )
    op.create_index(op.f('ix_sensor_logs_timestamp'), 'sensor_logs', ['timestamp'], unique=False)
    op.create_index(op.f('ix_sensor_logs_id'), 'sensor_logs', ['id'], unique=False)
    op.create_index(op.f('ix_sensor_logs_device_id'), 'sensor_logs', ['device_id'], unique=False)
    op.create_index(op.f('ix_sensor_logs_cat_id'), 'sensor_logs', ['cat_id'], unique=False)
