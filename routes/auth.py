from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.auth import RegisterSchema, LoginSchema
from services.auth_service import register_user, login_user
from core.database import get_db

router = APIRouter()


# =========================
# REGISTER
# =========================
@router.post("/register")
def register(data: RegisterSchema, db: Session = Depends(get_db)):
    user = register_user(
        db=db,
        email=data.email,
        password=data.password,
        role=data.role,
        tenant_id=data.tenant_id
    )

    return {
        "message": "user created",
        "user_id": str(user.id)
    }


# =========================
# LOGIN
# =========================
@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):

    token = login_user(db, data.email, data.password)

    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"access_token": token}