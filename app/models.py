import enum
from datetime import datetime
from decimal import Decimal

from sqlalchemy import CheckConstraint, DateTime, Enum, Identity, Numeric, String, func, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Category(str, enum.Enum):
    foundation = "foundation"
    walls = "walls"
    roof = "roof"
    openings = "openings"
    other = "other"


class ItemStatus(str, enum.Enum):
    planned = "planned"
    in_progress = "in_progress"
    done = "done"


class Item(Base):
    __tablename__ = "items"
    __table_args__ = (
        CheckConstraint("quantity > 0", name="ck_items_quantity_positive"),
        CheckConstraint("cost_kzt >= 0", name="ck_items_cost_non_negative"),
    )

    id: Mapped[int] = mapped_column(Identity(), primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    category: Mapped[Category] = mapped_column(
        Enum(Category, name="category", native_enum=True)
    )
    unit: Mapped[str] = mapped_column(String(32))
    quantity: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    cost_kzt: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    status: Mapped[ItemStatus] = mapped_column(
        Enum(ItemStatus, name="item_status", native_enum=True),
        default=ItemStatus.planned,
        server_default=text("'planned'"),
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
