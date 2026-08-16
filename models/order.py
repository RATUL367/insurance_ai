from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Order(Base):
    """SQLAlchemy model for the 'order' table."""

    __tablename__ = "order"

    id = Column(Integer, primary_key=True, index=True)
    order_no = Column(String(50), nullable=False)
    product_ids = Column(String(255), nullable=False)
    billable_amount = Column(String(50), nullable=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
