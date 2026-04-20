from pydantic import BaseModel

class PlanResponse(BaseModel):
    id: str
    name: str
    price: int
    max_usage: int

    class Config:
        from_attributes = True