from fastapi import APIRouter, HTTPException
from .models import ShipmentCreate, ShipmentUpdate, ShipmentRead
from .database import shipments_db

router = APIRouter(prefix="/shipments", tags=["Shipments"])


@router.get("/", response_model=list[ShipmentRead])
def get_all_shipments():
    return list(shipments_db.values())


@router.get("/{shipment_id}", response_model=ShipmentRead)
def get_shipment(shipment_id: int):
    shipment = shipments_db.get(shipment_id)
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipment


@router.post("/", response_model=ShipmentRead, status_code=201)
def create_shipment(data: ShipmentCreate):
    new_id = max(shipments_db.keys()) + 1
    shipment = {
        "id": new_id,
        **data.model_dump()
    }
    shipments_db[new_id] = shipment
    return shipment


@router.put("/{shipment_id}", response_model=ShipmentRead)
def update_shipment(shipment_id: int, data: ShipmentUpdate):
    shipment = shipments_db.get(shipment_id)
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")

    update_data = data.model_dump(exclude_unset=True)
    shipment.update(update_data)
    return shipment
