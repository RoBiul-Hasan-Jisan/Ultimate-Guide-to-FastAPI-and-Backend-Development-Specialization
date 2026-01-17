from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True

items_db = {
    1: {"name": "Laptop", "price": 1200, "in_stock": True},
    2: {"name": "Phone", "price": 800, "in_stock": True}
}

@app.delete("/items/{item_id}")
def delete_item(item_id: int, force: bool = Query(False)):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    if not force:
        raise HTTPException(status_code=400, detail="Use force=true to delete")
    
    deleted_item = items_db.pop(item_id)
    return {"message": "Item deleted", "item": deleted_item}




''' 

DELETE is used to remove a resource from the server.
Typically identified by a path parameter (like id).
-> Difference between DELETE and PUT/PATCH?

 DELETE → removes resource
 PUT → replaces resource
 PATCH → updates resource partially

-> What status code should DELETE return?

 200 OK if deleted, 404 if not found, 204 No Content also possible

-> Can DELETE have request body?

 Technically yes, but not recommended; usually path + query params

-> How to handle optional behavior in DELETE?

 Use query parameters, e.g., force=true

'''