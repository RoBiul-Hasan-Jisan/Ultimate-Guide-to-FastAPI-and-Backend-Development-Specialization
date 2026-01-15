from fastapi import FastAPI

app = FastAPI()

#  STATIC ROUTE — FIRST
@app.get("/users/me")
def get_current_user():
    return {"user": "current user"}

#  SPECIFIC ROUTE — SECOND
@app.get("/users/admin")
def get_admin_user():
    return {"user": "admin"}

#  DYNAMIC ROUTE — LAST
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}



'''  
Route ordering means FastAPI matches routes in the order they are defined in the code.


How to Avoid Route Ordering Bugs
Rule 1

Static routes before dynamic routes

Rule 2

More specific → Less specific

Rule 3

Use prefixes (/me, /all, /latest)

'''