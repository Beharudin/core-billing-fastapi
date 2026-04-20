import enum

class SubscriptionStatus(str, enum.Enum):
    active = "active"
    past_due = "past_due"
    canceled = "canceled"

class InvoiceStatus(str, enum.Enum):
    draft = "draft"
    open = "open"
    paid = "paid"

class PaymentStatus(str, enum.Enum):
    success = "success"
    failed = "failed"

class UserRole(str, enum.Enum):
    tenant_user = "tenant_user"
    admin = "admin"
    tenant_admin = "tenant_admin"

class PlanType(str, enum.Enum):
    fixed = "fixed"
    usage_based = "usage_based"
    hybrid = "hybrid"