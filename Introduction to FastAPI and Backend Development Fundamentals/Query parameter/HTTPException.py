from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id < 1:
        raise HTTPException(
            status_code=400,
            detail="Item ID must be greater than 0"
        )
    return {"item_id": item_id}
# /items/5 →  yeap returns {"item_id": 5}

#/items/0 → no returns:

@app.get("/users/{user_id}")
def get_user(user_id: int):
    users = {1: "Alice", 2: "Bob"}

    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return {"user": users[user_id]}




#/users/1 →  yeap{"user": "Alice"}

#/users/10 → no {"detail": "User not found"}
'''
HTTPException is a FastAPI class that lets you manually raise HTTP errors with a status code and a custom message

-> Difference between 422 and 400?

 422 → automatic validation error (type, missing field)
 400 → manual business logic error

-> Q2: Can you return a dict instead of raising HTTPException?

 No, that won’t set HTTP status code

-> Can HTTPException have custom headers?

 Yes, useful for auth or logging

-> How to catch HTTPException globally?

 Use @app.exception_handler(HTTPException)


'''