from sqlalchemy import Column, ForeignKey, String, DateTime
from sqlalchemy.dialects.postgresql import UUID
from core.database import Base
from models.enums import SubscriptionStatus
import uuid
from datetime import datetime

class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"))
    plan_id = Column(UUID(as_uuid=True), ForeignKey("plans.id"))

    status = Column(String, default=SubscriptionStatus.active.value)
    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime)