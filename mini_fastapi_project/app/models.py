from pydantic import BaseModel, Field
from typing import Optional
from .enums import ShipmentStatus

# CREATE (Input)
class ShipmentCreate(BaseModel):
    weight: float = Field(gt=0, description="Weight must be greater than 0")
    content: str = Field(min_length=3)
    status: ShipmentStatus = ShipmentStatus.pending


# UPDATE (Partial)
class ShipmentUpdate(BaseModel):
    weight: Optional[float] = Field(default=None, gt=0)
    content: Optional[str] = None
    status: Optional[ShipmentStatus] = None


# READ (Response)
class ShipmentRead(BaseModel):
    id: int
    weight: float
    content: str
    status: ShipmentStatus
