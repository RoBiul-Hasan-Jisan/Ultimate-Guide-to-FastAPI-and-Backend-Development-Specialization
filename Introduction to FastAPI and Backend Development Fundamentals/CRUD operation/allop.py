from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional, List

app = FastAPI(title="Perfect CRUD API", version="1.0")

# Pydantic Models
class Item(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    price: float = Field(..., gt=0)
    in_stock: bool = True

class ItemUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=50)
    price: Optional[float] = Field(None, gt=0)
    in_stock: Optional[bool] = None

# Mock Database
items_db = {}

#  POST: Create an Item
@app.post("/items", response_model=Item)
def create_item(item: Item):
    item_id = len(items_db) + 1
    items_db[item_id] = item.dict()
    return items_db[item_id]

#  GET: Read Item(s)
@app.get("/items", response_model=List[Item])
def get_all_items():
    return list(items_db.values())

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]

#  PUT: Update Entire Item
@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item: Item):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    items_db[item_id] = item.dict()
    return items_db[item_id]

#  PATCH: Partial Update
@app.patch("/items/{item_id}", response_model=Item)
def patch_item(item_id: int, item: ItemUpdate):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    stored_item = items_db[item_id]
    update_data = item.dict(exclude_unset=True)  # Only update fields sent
    stored_item.update(update_data)
    items_db[item_id] = stored_item
    return stored_item

#  DELETE: Remove Item
@app.delete("/items/{item_id}")
def delete_item(item_id: int, force: bool = Query(False, description="Set true to delete")):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    if not force:
        raise HTTPException(status_code=400, detail="Use force=true to delete item")
    
    deleted_item = items_db.pop(item_id)
    return {"message": "Item deleted successfully", "item": deleted_item}
