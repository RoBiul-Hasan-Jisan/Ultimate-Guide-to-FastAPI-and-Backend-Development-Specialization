from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List

app = FastAPI()

class Item(BaseModel):
    name: str = Field(..., min_length=2)
    price: float = Field(..., gt=0)
    in_stock: bool = True

@app.post("/items", response_model=Item)
def create_item(item: Item, notify: bool = Query(False)):
    if item.name.lower() == "forbidden":
        raise HTTPException(status_code=400, detail="Forbidden item")
    return item

@app.post("/bulk-items")
def create_bulk(items: List[Item]):
    return {"count": len(items), "items": items}


'''  

Request Body is the data sent from client to server in POST, PUT, PATCH requests (usually JSON).
Unlike query or path parameters, body data is in the request payload.

FastAPI automatically parses JSON to Python objects.

->Difference between Query Params and Request Body?

 Query → optional filters
 Body → main resource data

-> Can you send list or nested objects in body?

 Yes, using List or nested Pydantic models

-> How does validation work?

 Using type hints + Field constraints → FastAPI auto raises 422

-> How to limit fields returned?

 Use response_model
'''