from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

def test_create_and_get_item():
    payload = {"title": "Тестовый цемент М500", "category": "foundation", "unit": "мешок", "quantity": 10, "cost_kzt": 20000, "status": "planned"}
    create_res = client.post("/items", json=payload)
    assert create_res.status_code in (200, 201)
    data = create_res.json()
    item_id = data["item"]["id"] if "item" in data else data["id"]
    get_res = client.get(f"/items/{item_id}")
    assert get_res.status_code == 200

def test_update_item():
    create_res = client.post("/items", json={"title": "Песок для стяжки", "category": "foundation", "unit": "тонна", "quantity": 5, "cost_kzt": 25000, "status": "planned"})
    data = create_res.json()
    item_id = data["item"]["id"] if "item" in data else data["id"]
    patch_res = client.patch(f"/items/{item_id}", json={"status": "done", "cost_kzt": 27000})
    assert patch_res.status_code == 200

def test_validation_error_negative_cost():
    res = client.post("/items", json={"title": "Ошибка цены", "category": "walls", "unit": "м3", "quantity": 1, "cost_kzt": -500, "status": "planned"})
    assert res.status_code == 422
