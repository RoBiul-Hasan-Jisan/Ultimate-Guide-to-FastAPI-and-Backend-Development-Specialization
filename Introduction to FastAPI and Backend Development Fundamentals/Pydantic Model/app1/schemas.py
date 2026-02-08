from pydantic import BaseModel, Field
from enum import Enum

class TrafficLevel(int, Enum):
    low = 1
    medium = 2
    high = 3

class DeliveryRequest(BaseModel):
    weight: float = Field(gt=0, le=25)
    distance_km: float = Field(gt=0)
    traffic: TrafficLevel

class DeliveryResponse(BaseModel):
    estimated_days: float
