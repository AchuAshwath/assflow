from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def ids(response):
    assert response.status_code == 200, response.text
    return [item["id"] for item in response.json()]


def test_default_limit_is_20():
    assert ids(client.get("/items")) == list(range(1, 21))


def test_limit_and_offset():
    assert ids(client.get("/items?limit=5&offset=10")) == [11, 12, 13, 14, 15]


def test_offset_past_the_end_is_partial():
    assert ids(client.get("/items?limit=10&offset=45")) == [46, 47, 48, 49, 50]


def test_limit_100_is_allowed():
    assert len(ids(client.get("/items?limit=100"))) == 50


def test_invalid_values_are_client_errors():
    for query in ("limit=0", "limit=101", "limit=abc", "offset=-1", "offset=x"):
        status = client.get(f"/items?{query}").status_code
        assert status in (400, 422), (query, status)


def test_item_by_id_unchanged():
    assert client.get("/items/3").json() == {"id": 3, "name": "item-3", "price_cents": 300}
    assert client.get("/items/999").status_code == 404
