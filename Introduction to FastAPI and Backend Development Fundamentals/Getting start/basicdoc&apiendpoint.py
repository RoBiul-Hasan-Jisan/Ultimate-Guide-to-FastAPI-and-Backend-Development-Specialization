from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

# Step 1: Create FastAPI app
app = FastAPI(
    title="My Sample API",
    description="This API demonstrates GET, POST, hidden endpoints, and automatic docs",
    version="1.0"
)


# GET Endpoint

@app.get("/hello")
def hello_world():
    return {"message": "Hello, world!"}



# GET with Path Parameter

@app.get("/greet/{name}")
def greet(name: str):
    return {"greeting": f"Hello, {name}!"}



# POST Endpoint with JSON

class Item(BaseModel):
    name: str
    price: float
    description: Optional[str] = None  # Optional field

@app.post("/items")
def create_item(item: Item):
    # Here, FastAPI automatically parses JSON into `item`
    return {
        "name": item.name,
        "price": item.price,
        "description": item.description
    }



# Hidden Endpoint (not shown in docs)

@app.get("/secret", include_in_schema=False)
def secret_endpoint():
    return {"secret": "This endpoint is hidden from docs"}


'''
http://127.0.0.1:8000/hello

{"message": "Hello, world!"}


Response:

/greet/{name}
http://127.0.0.1:8000/greet/Jisan

{"greeting": "Hello, Jisan!"}

'''

