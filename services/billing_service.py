from fastapi import HTTPException
from models.subscription import Subscription
from models.invoice import Invoice
from models.payment import Payment
from models.usage import Usage
from models.plan import Plan
from models.tenant import Tenant
import uuid

def get_all_plans(db):
    return db.query(Plan).all()

def create_plan_service(db, name, price, plan_type="fixed", max_usage=None):
    plan = Plan(name=name, price=price, plan_type=plan_type, max_usage=max_usage)
    db.add(plan)
    db.commit()
    db.refresh(plan)
    return plan


def create_subscription(db, tenant_id, plan_id):
    existing = db.query(Subscription).filter(
        Subscription.tenant_id == tenant_id,
        Subscription.status == "active"
    ).first()

    if existing:
        raise HTTPException(400, "Active subscription already exists")
    

    sub = Subscription(
        tenant_id=tenant_id,
        plan_id=uuid.UUID(plan_id),
        status="active"
    )
    db.add(sub)
    db.commit()

    # Generate initial invoice
    generate_invoice(db, tenant_id)

    return sub


def record_usage(db, tenant_id, feature, quantity, subscription_id):
    usage = Usage(
        tenant_id=tenant_id,
        feature=feature,
        quantity=quantity,
        subscription_id=None  # Temporarily None until db is updated
    )
    db.add(usage)
    db.commit()
    return usage


def get_invoices(db, tenant_id):
    return db.query(Invoice).filter_by(tenant_id=tenant_id).all()


def pay_invoice(db, invoice_id, amount):
    
    invoice = db.query(Invoice).filter_by(id=uuid.UUID(invoice_id)).first()

    if not invoice:
        raise HTTPException(404, "Invoice not found")

    if invoice.status == "paid":
        raise HTTPException(400, "Already paid")

    payment = Payment(
        invoice_id=uuid.UUID(invoice_id),
        amount=amount,
        status="success"
    )
    db.add(payment)

    invoice.status = "paid"

    db.commit()
    return payment


def generate_invoice(db, tenant_id):
    # Get active subscription
    subscription = db.query(Subscription).filter(
        Subscription.tenant_id == tenant_id,
        Subscription.status == "active"
    ).first()

    if not subscription:
        raise HTTPException(400, "No active subscription")

    # Calculate usage costs (simplified) - for all usage of tenant
    usages = db.query(Usage).filter(
        Usage.tenant_id == tenant_id
    ).all()

    total_usage_cost = sum(u.quantity * 0.1 for u in usages)  # Example pricing

    plan = db.query(Plan).filter(Plan.id == subscription.plan_id).first()
    total_amount = plan.price + total_usage_cost

    invoice = Invoice(
        tenant_id=tenant_id,
        amount=int(total_amount),
        status="open"
    )
    db.add(invoice)
    db.commit()
    db.refresh(invoice)
    return invoice


def get_subscriptions(db, tenant_id):
    return db.query(Subscription).filter(Subscription.tenant_id == tenant_id).all()


def cancel_subscription(db, subscription_id, tenant_id):
    subscription = db.query(Subscription).filter(
        Subscription.id == uuid.UUID(subscription_id),
        Subscription.tenant_id == tenant_id
    ).first()

    if not subscription:
        raise HTTPException(404, "Subscription not found")

    if subscription.status == "canceled":
        raise HTTPException(400, "Already canceled")

    subscription.status = "canceled"
    db.commit()
    return subscription


def get_usage(db, tenant_id):
    return db.query(Usage).filter(Usage.tenant_id == tenant_id).all()


def get_all_subscriptions(db):
    return db.query(Subscription).all()