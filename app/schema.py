from typing import Optional
from pydantic import BaseModel, ConfigDict

class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    brand: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class ItemRead(ItemCreate):
    id: int

class ItemUpdate(ItemCreate):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    brand: Optional[str] = None

    







