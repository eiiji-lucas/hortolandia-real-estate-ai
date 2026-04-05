from pydantic import BaseModel
from typing import Optional

class PropertyResponse(BaseModel):
    id: int
    title: str
    neighborhood: str
    city: str
    state: str
    property_type: str
    price: float
    area_m2: float
    bedrooms: int
    bathrooms: int
    parking_spaces: int
    latitude: Optional[float] = None
    longitude: Optional[float] = None

    class Config:
        from_attributes = True