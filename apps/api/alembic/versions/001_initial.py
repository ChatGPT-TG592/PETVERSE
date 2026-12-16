"""Initial migration

Revision ID: 001
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        'users',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('yunohost_uid', sa.String(length=64), nullable=True),
        sa.Column('username', sa.String(length=64), nullable=False),
        sa.Column('display_name', sa.String(length=128), nullable=True),
        sa.Column('email', sa.String(length=256), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='true'),
        sa.Column('is_admin', sa.Boolean(), nullable=False, server_default='false'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()')),
        sa.Column('last_login_at', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('yunohost_uid', name='uq_users_yunohost_uid'),
    )
    op.create_index('ix_users_yunohost_uid', 'users', ['yunohost_uid'], unique=True)

    op.create_table(
        'pets',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('owner_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('name', sa.String(length=64), nullable=False),
        sa.Column('species', sa.String(length=32), nullable=False),
        sa.Column('personality', sa.String(length=32), nullable=False, server_default='curious'),
        sa.Column('mood', sa.String(length=32), nullable=False, server_default='content'),
        sa.Column('behavior_state', sa.String(length=32), nullable=False, server_default='idle'),
        sa.Column('hunger', sa.Integer(), nullable=False, server_default='80'),
        sa.Column('thirst', sa.Integer(), nullable=False, server_default='80'),
        sa.Column('energy', sa.Integer(), nullable=False, server_default='80'),
        sa.Column('happiness', sa.Integer(), nullable=False, server_default='80'),
        sa.Column('cleanliness', sa.Integer(), nullable=False, server_default='80'),
        sa.Column('stimulation', sa.Integer(), nullable=False, server_default='80'),
        sa.Column('experience', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('level', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('last_interaction_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()')),
        sa.Column('last_needs_update_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()')),
        sa.Column('born_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()')),
        sa.Column('custom_data', postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default='{}'),
        sa.ForeignKeyConstraint(['owner_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('ix_pets_owner_id', 'pets', ['owner_id'])
    op.create_index('ix_pets_species', 'pets', ['species'])

    op.create_table(
        'memories',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('pet_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('memory_type', sa.String(length=32), nullable=False),
        sa.Column('importance', sa.Integer(), nullable=False, server_default='5'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()')),
        sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(['pet_id'], ['pets.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('ix_memories_pet_id', 'memories', ['pet_id'])

    op.create_table(
        'interactions',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('pet_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('action_type', sa.String(length=32), nullable=False),
        sa.Column('user_message', sa.Text(), nullable=True),
        sa.Column('pet_response', sa.Text(), nullable=True),
        sa.Column('needs_before', postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default='{}'),
        sa.Column('needs_after', postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default='{}'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()')),
        sa.ForeignKeyConstraint(['pet_id'], ['pets.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('ix_interactions_pet_id', 'interactions', ['pet_id'])


def downgrade() -> None:
    op.drop_index('ix_interactions_pet_id', table_name='interactions')
    op.drop_table('interactions')
    op.drop_index('ix_memories_pet_id', table_name='memories')
    op.drop_table('memories')
    op.drop_index('ix_pets_species', table_name='pets')
    op.drop_index('ix_pets_owner_id', table_name='pets')
    op.drop_table('pets')
    op.drop_index('ix_users_yunohost_uid', table_name='users')
    op.drop_table('users')