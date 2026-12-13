from pydantic import BaseModel


class Item(BaseModel):
    id: int
    name: str
    price_cents: int
