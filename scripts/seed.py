from decimal import Decimal
from sqlalchemy import select
from app.database import SessionLocal
from app.models import Item, Category, ItemStatus

INITIAL_ITEMS = [
    {"name": "Цемент М400/М500", "category": Category.foundation, "unit": "мешок", "quantity": Decimal("120"), "cost_kzt": Decimal("240000"), "status": ItemStatus.planned},
    {"name": "Песок строительный", "category": Category.foundation, "unit": "тонна", "quantity": Decimal("25"), "cost_kzt": Decimal("125000"), "status": ItemStatus.planned},
    {"name": "Инсиблок (газоблок 300 мм)", "category": Category.walls, "unit": "м3", "quantity": Decimal("28"), "cost_kzt": Decimal("896000"), "status": ItemStatus.planned},
    {"name": "Профлист кровельный", "category": Category.roof, "unit": "м2", "quantity": Decimal("65"), "cost_kzt": Decimal("195000"), "status": ItemStatus.planned},
    {"name": "Окна ПВХ двухкамерные", "category": Category.openings, "unit": "шт", "quantity": Decimal("4"), "cost_kzt": Decimal("320000"), "status": ItemStatus.planned},
    {"name": "Двери (входная + 2 межкомнатные)", "category": Category.openings, "unit": "шт", "quantity": Decimal("3"), "cost_kzt": Decimal("250000"), "status": ItemStatus.planned},
]

def run_seed() -> None:
    with SessionLocal() as db:
        existing_names = set(db.scalars(select(Item.name)).all())
        added = 0
        for item_data in INITIAL_ITEMS:
            if item_data["name"] not in existing_names:
                db.add(Item(**item_data))
                added += 1
        db.commit()
        print(f"Добавлено записей: {added}")

if __name__ == "__main__":
    run_seed()
