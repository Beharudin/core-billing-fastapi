from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies.auth import require_tenant
from core.database import SessionLocal, get_db
from services.billing_service import *
from schemas.billing import SubscribeRequest, UsageCreate, PayRequest, CancelRequest
from dependencies.auth import get_current_user

router = APIRouter()

@router.get("/plans",)
def get_plans(db: Session=Depends(get_db),user=Depends(get_current_user)): 
    return get_all_plans(db)


@router.post("/subscribe")
def subscribe(data: SubscribeRequest, db: Session=Depends(get_db), user=Depends(require_tenant)):
    return create_subscription(db, user.tenant_id, data.plan_id)


@router.post("/usage")
def add_usage(data: UsageCreate, db: Session=Depends(get_db), user=Depends(require_tenant)):
    
    return record_usage(db, user.tenant_id, data.feature, data.quantity, data.subscription_id)


@router.get("/invoices")
def invoices(db: Session=Depends(get_db), user=Depends(require_tenant)):
    return get_invoices(db, user.tenant_id)


@router.post("/generate-invoice")
def generate_invoice_endpoint(db: Session=Depends(get_db), user=Depends(require_tenant)):
    return generate_invoice(db, user.tenant_id)


@router.post("/pay")
def pay(data: PayRequest, db: Session=Depends(get_db), user=Depends(require_tenant)):
    return pay_invoice(db, data.invoice_id, data.amount)


@router.get("/subscriptions")
def get_subscriptions_endpoint(db: Session=Depends(get_db), user=Depends(require_tenant)):
    return get_subscriptions(db, user.tenant_id)


@router.post("/cancel-subscription")
def cancel_subscription_endpoint(data: CancelRequest, db: Session=Depends(get_db), user=Depends(require_tenant)):
    return cancel_subscription(db, data.subscription_id, user.tenant_id)


@router.get("/usage")
def get_usage_endpoint(db: Session=Depends(get_db), user=Depends(require_tenant)):
    return get_usage(db, user.tenant_id)