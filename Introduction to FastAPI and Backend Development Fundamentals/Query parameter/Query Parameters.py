from fastapi import FastAPI

app = FastAPI()

@app.get("/items")
def get_items(category: str | None = None):
    return {"category": category}

# /items
# /items?category=phone


''' 
Query parameters are optional values passed in the URL after ? to filter, search, or paginate data
/items?category=books&page=2


-> How does FastAPI validate query params?

 Using type hints and Pydantic.

-> How to enforce limits?

 Use Query() constraints.

-> Difference between Query and Path?

 Query is optional filtering, Path identifies resources.

'''