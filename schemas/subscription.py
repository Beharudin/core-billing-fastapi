from pydantic import BaseModel

class SubscriptionCreate(BaseModel):
    plan_id: str


class SubscriptionResponse(BaseModel):
    id: str
    plan_id: str
    status: str

    class Config:
        from_attributes = True