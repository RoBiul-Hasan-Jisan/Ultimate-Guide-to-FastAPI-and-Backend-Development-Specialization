from fastapi import FastAPI
from .routes import router

app = FastAPI(
    title="Mini Shipment API",
    description="FastAPI + Pydantic Demo Project",
    version="1.0.0"
)

app.include_router(router)
