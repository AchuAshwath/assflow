from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_items_unchanged():
    assert client.get("/items/3").json() == {"id": 3, "name": "item-3", "price_cents": 300}
    assert client.get("/items/999").status_code == 404
