from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True

class ItemUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    in_stock: Optional[bool] = None

items_db = {
    1: {"name": "Laptop", "price": 1200, "in_stock": True},
    2: {"name": "Phone", "price": 800, "in_stock": True}
}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: ItemUpdate, notify: bool = Query(False)):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    stored_item = items_db[item_id]
    update_data = item.dict(exclude_unset=True)
    stored_item.update(update_data)
    
    return {"item": stored_item, "notify": notify}

'''  
PUT is used to update a resource completely on the server.
Unlike POST, which creates, PUT replaces existing data at a specified resource.

->Difference between PUT and PATCH?

 PUT → complete replacement, all fields required
 PATCH → partial update, optional fields

-> Q2: Can PUT return 404?

 Yes, if resource does not exist

-> Q3: Can PUT have query parameters?

 Yes, optional metadata like notify=true

-> Q4: How do you update only certain fields?

 Use exclude_unset=True with Pydantic optional fields

'''