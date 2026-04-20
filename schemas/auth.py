from uuid import UUID

from pydantic import BaseModel, EmailStr


class RegisterSchema(BaseModel):
    email: EmailStr
    password: str
    role: str = "tenant_user"
    tenant_id: UUID = None


class LoginSchema(BaseModel):
    email: EmailStr
    password: str