from  pydantic import BaseModel, EmailStr

class CreateTenant(BaseModel):
    email: EmailStr
    password: str