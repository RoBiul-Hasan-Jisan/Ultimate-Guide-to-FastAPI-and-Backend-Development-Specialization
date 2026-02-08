'''
| Without Pydantic | With Pydantic        |
| ---------------- | -------------------- |
| Manual checks    | Automatic validation |
| Runtime crashes  | Safe rejection       |
| Dirty data       | Clean data           |
| Hard debugging   | Clear errors         |
| Weak ML inputs   | Reliable ML models   |
'''

from fastapi import FastAPI
from app.schemas import DeliveryRequest, DeliveryResponse

app = FastAPI(title="Delivery Prediction API")

@app.get("/")
def root():
    return {"message": "FastAPI + Pydantic is working 🚀"}

@app.post("/predict", response_model=DeliveryResponse)
def predict_delivery(data: DeliveryRequest):
    # Dummy ML logic
    days = (data.distance_km / 100) + data.weight
    days += data.traffic * 2

    return DeliveryResponse(estimated_days=round(days, 2))
