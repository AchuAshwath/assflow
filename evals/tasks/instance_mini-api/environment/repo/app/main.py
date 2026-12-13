from fastapi import FastAPI, HTTPException

from app.models import Item

app = FastAPI(title="mini-api")

ITEMS: list[Item] = [Item(id=i, name=f"item-{i}", price_cents=100 * i) for i in range(1, 51)]


@app.get("/items")
def list_items() -> list[Item]:
    return ITEMS


@app.get("/items/{item_id}")
def get_item(item_id: int) -> Item:
    for item in ITEMS:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")
