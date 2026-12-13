from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Item
from app.schemas import ItemCreate, ItemDetail, ItemList, ItemRead, ItemUpdate

router = APIRouter(prefix="/items", tags=["items"])


def project_total(db: Session) -> Decimal:
    total = db.scalar(select(func.coalesce(func.sum(Item.cost_kzt), 0)))
    return Decimal(total or 0)


def get_item_or_404(db: Session, item_id: int) -> Item:
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Запись не найдена")
    return item


@router.post("", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate, db: Session = Depends(get_db)) -> Item:
    item = Item(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("", response_model=ItemList)
def list_items(db: Session = Depends(get_db)) -> ItemList:
    items = db.scalars(select(Item).order_by(Item.id)).all()
    return ItemList(
        items=items,
        count=len(items),
        project_total_cost_kzt=project_total(db),
    )


@router.get("/{item_id}", response_model=ItemDetail)
def get_item(item_id: int, db: Session = Depends(get_db)) -> ItemDetail:
    item = get_item_or_404(db, item_id)
    return ItemDetail(item=item, project_total_cost_kzt=project_total(db))


@router.patch("/{item_id}", response_model=ItemDetail)
def update_item(item_id: int, payload: ItemUpdate, db: Session = Depends(get_db)) -> ItemDetail:
    changes = payload.model_dump(exclude_unset=True)
    if not changes or any(value is None for value in changes.values()):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Передайте status, quantity или cost_kzt",
        )
    item = get_item_or_404(db, item_id)
    for field, value in changes.items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return ItemDetail(item=item, project_total_cost_kzt=project_total(db))
