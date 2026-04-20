from pydantic import BaseModel
from datetime import datetime

class InvoiceCreate(BaseModel):
    amount: int


class InvoiceResponse(BaseModel):
    id: str
    amount: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True