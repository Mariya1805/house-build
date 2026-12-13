"""create items

Revision ID: create_items
Revises:
Create Date: 2026-12-13

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "create_items"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

category_enum = postgresql.ENUM(
    "foundation",
    "walls",
    "roof",
    "openings",
    "other",
    name="category",
    create_type=False,
)
status_enum = postgresql.ENUM(
    "planned",
    "in_progress",
    "done",
    name="item_status",
    create_type=False,
)


def upgrade() -> None:
    category_enum.create(op.get_bind(), checkfirst=True)
    status_enum.create(op.get_bind(), checkfirst=True)
    op.create_table(
        "items",
        sa.Column("id", sa.Integer(), sa.Identity(), primary_key=True),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("category", category_enum, nullable=False),
        sa.Column("unit", sa.String(length=32), nullable=False),
        sa.Column("quantity", sa.Numeric(12, 2), nullable=False),
        sa.Column("cost_kzt", sa.Numeric(12, 2), nullable=False),
        sa.Column(
            "status",
            status_enum,
            nullable=False,
            server_default=sa.text("'planned'"),
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.CheckConstraint("quantity > 0", name="ck_items_quantity_positive"),
        sa.CheckConstraint("cost_kzt >= 0", name="ck_items_cost_non_negative"),
    )


def downgrade() -> None:
    op.drop_table("items")
    status_enum.drop(op.get_bind(), checkfirst=True)
    category_enum.drop(op.get_bind(), checkfirst=True)
