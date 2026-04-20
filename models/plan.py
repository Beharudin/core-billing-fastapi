from sqlalchemy import Column, String, Integer
from sqlalchemy.dialects.postgresql import UUID
import uuid
from core.database import Base
from models.enums import PlanType

class Plan(Base):
    __tablename__ = "plans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String)
    price = Column(Integer)
    max_usage = Column(Integer, is_nullable=True)
    plan_type = Column(String, default=PlanType.fixed.value)