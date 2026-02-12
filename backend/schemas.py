from pydantic import BaseModel
from typing import Optional

class InteractionCreate(BaseModel):
    doctor_name: Optional[str] = None
    interaction_date: Optional[str] = None
    product_discussed: Optional[str] = None
    sentiment: Optional[str] = None
    materials_shared: Optional[str] = None
    follow_up_date: Optional[str] = None
    summary: Optional[str] = None

class InteractionUpdate(BaseModel):
    doctor_name: Optional[str] = None
    sentiment: Optional[str] = None
    follow_up_date: Optional[str] = None
