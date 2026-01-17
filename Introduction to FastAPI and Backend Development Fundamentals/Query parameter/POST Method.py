from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI()

class Item(BaseModel):
    name: str = Field(..., min_length=2)
    price: float = Field(..., gt=0)
    in_stock: bool = True

@app.post("/items", response_model=Item)
def create_item(item: Item, notify: bool = Query(False)):
    if item.name.lower() == "forbidden":
        raise HTTPException(status_code=400, detail="Forbidden item name")
    return item


''' 
POST is used to create a new resource on the server.
Unlike GET, data is sent in the request body, usually as JSON.

-> Difference between GET and POST?

  GET → fetch data (URL + query)
  POST → send data in body (create resource)

->  Can POST have query parameters?

   Yes, optional filters like notify

-> Q3: Why use Pydantic for POST?

 Validation, type safety, default values, auto docs

-> Q4: How to return only selected fields?

  Use response_model
'''