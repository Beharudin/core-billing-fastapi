from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies.auth import require_admin
from services.billing_service import *
from schemas.billing import PlanCreate
from schemas.tenant import CreateTenant
from core.database import get_db
from services.auth_service import get_all_tenants, create_tenant

router = APIRouter()

@router.post("/plans")
def create_plan(data: PlanCreate, admin=Depends(require_admin), db:Session=Depends(get_db)):
    return create_plan_service(db, data.name, data.price, data.plan_type, data.max_usage)


@router.get("/tenants")
def tenants(admin=Depends(require_admin), db: Session=Depends(get_db)):
    return get_all_tenants(db)

@router.post("/tenants")
def create_tenant_user(data: CreateTenant, admin=Depends(require_admin), db: Session =Depends(get_db)):
    return create_tenant(db, email=data.email, password=data.password)

@router.get("/subscriptions")
def get_all_subscriptions_endpoint(admin=Depends(require_admin), db: Session=Depends(get_db)):
    return get_all_subscriptions(db)