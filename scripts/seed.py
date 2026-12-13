from decimal import Decimal
from sqlalchemy import select
from app.database import SessionLocal
from app.models import BuildItem, Category, ItemStatus

INITIAL_ITEMS = [
    {"title": "Цемент М400/М500", "category": Category.foundation, "unit": "мешок", "quantity": Decimal("120"), "cost_kzt": Decimal("240000"), "status": ItemStatus.planned},
    {"title": "Песок строительный", "category": Category.foundation, "unit": "тонна", "quantity": Decimal("25"), "cost_kzt": Decimal("125000"), "status": ItemStatus.planned},
    {"title": "Инсиблок (газоблок 300 мм)", "category": Category.walls, "unit": "м3", "quantity": Decimal("28"), "cost_kzt": Decimal("896000"), "status": ItemStatus.planned},
    {"title": "Профлист кровельный", "category": Category.roof, "unit": "м2", "quantity": Decimal("65"), "cost_kzt": Decimal("195000"), "status": ItemStatus.planned},
    {"title": "Окна ПВХ двухкамерные", "category": Category.openings, "unit": "шт", "quantity": Decimal("4"), "cost_kzt": Decimal("320000"), "status": ItemStatus.planned},
    {"title": "Двери (входная + 2 межкомнатные)", "category": Category.openings, "unit": "шт", "quantity": Decimal("3"), "cost_kzt": Decimal("250000"), "status": ItemStatus.planned},
]

def run_seed() -> None:
    with SessionLocal() as db:
        existing_titles = set(db.scalars(select(BuildItem.title)).all())
        added = 0
        for item_data in INITIAL_ITEMS:
            if item_data["title"] not in existing_titles:
                db.add(BuildItem(**item_data))
                added += 1
        db.commit()
        print(f"Добавлено записей: {added}")

if __name__ == "__main__":
    run_seed()
