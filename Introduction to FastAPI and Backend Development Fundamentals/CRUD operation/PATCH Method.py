from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class ItemUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2)
    price: Optional[float] = Field(None, gt=0)
    in_stock: Optional[bool] = None

items_db = {
    1: {"name": "Laptop", "price": 1200, "in_stock": True},
    2: {"name": "Phone", "price": 800, "in_stock": True}
}

@app.patch("/items/{item_id}")
def patch_item(item_id: int, item: ItemUpdate, notify: bool = Query(False)):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    stored_item = items_db[item_id]
    update_data = item.dict(exclude_unset=True)
    stored_item.update(update_data)
    
    return {"item": stored_item, "notify": notify}



''' 
PATCH is used to update only specific fields of a resource.
Unlike PUT, which replaces the whole resource, PATCH modifies only the provided fields.


-> Difference between PUT and PATCH?

 PUT → replace full resource, all fields required
 PATCH → update only provided fields

->  Can PATCH have query parameters?

 Yes, optional metadata or flags

-> How do you skip fields not sent in request?

 Use exclude_unset=True with Pydantic model

-> What status code for missing resource?

 404 Not Found
 
'''