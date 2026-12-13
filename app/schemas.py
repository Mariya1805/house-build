from datetime import datetime
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, PlainSerializer, field_validator, model_validator

from app.models import Category, ItemStatus


def _as_json_number(value: Decimal) -> int | float:
    if value == value.to_integral_value():
        return int(value)
    return float(value)


Money = Annotated[
    Decimal,
    PlainSerializer(_as_json_number, return_type=int | float, when_used="json"),
]


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    category: Category
    unit: str = Field(min_length=1, max_length=32)
    quantity: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    cost_kzt: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    status: ItemStatus = ItemStatus.planned

    @field_validator("name", "unit")
    @classmethod
    def strip_text(cls, value: str) -> str:
        text = value.strip()
        if not text:
            raise ValueError("Поле не может быть пустым")
        return text


class ItemUpdate(BaseModel):
    status: ItemStatus | None = None
    quantity: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)
    cost_kzt: Decimal | None = Field(default=None, ge=0, max_digits=12, decimal_places=2)

    @model_validator(mode="after")
    def require_a_change(self) -> "ItemUpdate":
        if not self.model_fields_set:
            raise ValueError("Передайте status, quantity или cost_kzt")
        return self


class ItemRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: Category
    unit: str
    quantity: Money
    cost_kzt: Money
    status: ItemStatus
    created_at: datetime
    updated_at: datetime


class ItemList(BaseModel):
    items: list[ItemRead]
    count: int
    project_total_cost_kzt: Money


class ItemDetail(BaseModel):
    item: ItemRead
    project_total_cost_kzt: Money
