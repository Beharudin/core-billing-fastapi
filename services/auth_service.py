from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.user import User
from models.tenant import Tenant
from core.security import hash_password, verify_password, create_token


def register_user(db: Session, email: str, password: str, role: str, tenant_id: str = None):
    if role !="admin" and not tenant_id:
        raise ValueError("Tenant is required for users")
    
    if role != "admin" and tenant_id:
        tenant=db.query(Tenant).filter(Tenant.id==tenant_id).first()
        if not tenant:
            raise ValueError("Tenant does not exist")
    
    if role == "admin":
        tenant_id = None

    user = User(
        email=email,
        password=hash_password(password),
        role=role,
        tenant_id=tenant_id
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def login_user(db: Session, email: str, password: str):

    user = db.query(User).filter(User.email == email).first()

    if not user or not verify_password(password, user.password):
        return None

    token = create_token({
        "sub": str(user.id),
        "tenant_id": str(user.tenant_id) if user.tenant_id else None,
        "role": user.role
    })

    return token

def get_all_tenants(db):
    return db.query(Tenant).all()

def create_tenant(db : Session, email: str, password: str):
    tenant= Tenant(
        email=email,
        password=hash_password(password)
    )
    db.add(tenant)
    db.commit()
    db.refresh(tenant)
    return tenant