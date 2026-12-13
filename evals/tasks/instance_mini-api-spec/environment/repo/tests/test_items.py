from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_item():
    response = client.get("/items/3")
    assert response.status_code == 200
    assert response.json() == {"id": 3, "name": "item-3", "price_cents": 300}


def test_get_missing_item():
    response = client.get("/items/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}
