from fastapi import APIRouter, HTTPException
from app.models import Item, ItemResponse
from app import database

router = APIRouter(tags=["items"])


@router.get("/items", response_model=list[Item])
def list_items():
    return database.get_all()


@router.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    item = database.get_by_id(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.post("/items", response_model=Item, status_code=201)
def create_item(item: Item):
    data = database.create(item.model_dump(exclude={"id"}))
    return data


@router.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item: Item):
    updated = database.update(item_id, item.model_dump(exclude={"id"}))
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated


@router.delete("/items/{item_id}", response_model=ItemResponse)
def delete_item(item_id: int):
    item = database.get_by_id(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    database.delete(item_id)
    return {"message": "Item deleted", "item": item}
