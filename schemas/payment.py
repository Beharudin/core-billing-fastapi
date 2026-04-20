from pydantic import BaseModel

class PaymentCreate(BaseModel):
    invoice_id: str
    amount: int


class PaymentResponse(BaseModel):
    id: str
    amount: int
    status: str

    class Config:
        from_attributes = True