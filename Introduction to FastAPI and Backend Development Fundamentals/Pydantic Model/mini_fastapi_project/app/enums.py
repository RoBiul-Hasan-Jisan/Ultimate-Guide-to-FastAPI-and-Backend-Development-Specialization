from enum import Enum

class ShipmentStatus(str, Enum):
    pending = "pending"
    shipped = "shipped"
    delivered = "delivered"
