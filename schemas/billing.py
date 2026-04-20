from pydantic import BaseModel
from typing import Optional

class UsageCreate(BaseModel):
    feature: str
    quantity: int
    subscription_id: str

class UsageResponse(BaseModel):
    id: str
    feature: str
    quantity: int

    class Config:
        from_attributes = True

class SubscribeRequest(BaseModel):
    plan_id: str

class PayRequest(BaseModel):
    invoice_id: str
    amount: int

class CancelRequest(BaseModel):
    subscription_id: str

class PlanCreate(BaseModel):
    name: str
    price: int
    plan_type: Optional[str] = "fixed"
    max_usage: Optional[int] = None

class PlanResponse(BaseModel):
    id: str
    name: str
    price: int

    class Config:
        from_attributes = True