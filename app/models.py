from pydantic import BaseModel


class Item(BaseModel):
    id: int | None = None
    name: str
    price: float
    description: str = ""


class ItemResponse(BaseModel):
    message: str
    item: Item
