"""Migração do banco

Revision ID: 572cc9b1407f
Revises: b4dce058177c
Create Date: 2026-12-03 16:15:10.271722

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '572cc9b1407f'
down_revision: Union[str, Sequence[str], None] = 'b4dce058177c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
  """Upgrade schema."""
  with op.batch_alter_table('itens_pedidos') as batch_op:
    batch_op.alter_column(
        'observacao',
        existing_type=sa.VARCHAR(),
        type_=sa.String(length=50),
        nullable=True,
    )
    batch_op.drop_column('preco_unitario')

  with op.batch_alter_table('pedidos') as batch_op:
    batch_op.add_column(
        sa.Column(
            'data_criacao',
            sa.Date(),
            server_default=sa.func.current_date(),
            nullable=False,
        )
    )


def downgrade() -> None:
  """Downgrade schema."""
  with op.batch_alter_table('pedidos') as batch_op:
    batch_op.drop_column('data_criacao')

  with op.batch_alter_table('itens_pedidos') as batch_op:
    batch_op.add_column(
        sa.Column(
            'preco_unitario', sa.NUMERIC(precision=10, scale=2), nullable=False
        )
    )
    batch_op.alter_column(
        'observacao',
        existing_type=sa.String(length=50),
        type_=sa.VARCHAR(),
        nullable=False,
    )
