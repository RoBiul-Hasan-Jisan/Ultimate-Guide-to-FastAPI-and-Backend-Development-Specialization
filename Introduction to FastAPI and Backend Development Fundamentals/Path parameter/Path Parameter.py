







from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}")
def get_user(user_id: int):  # Add type hint
    return {
        "user_id": user_id
    }











'''
A path parameter is a variable part of the URL used to identify a specific resource.

/users/5
Here 5 is a path parameter.

-> What is a path parameter?

A dynamic part of the URL used to identify a resource.

-> How does FastAPI validate path parameters?

Using type hints and Pydantic validation.

'''