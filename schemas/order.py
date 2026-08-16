from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class OrderCreate(BaseModel):
    """Schema for creating a new Order."""
    order_no: str
    product_ids: str
    billable_amount: float


class OrderUpdate(BaseModel):
    """Schema for updating a Order. All fields optional."""
    order_no: Optional[str] = None
    product_ids: Optional[str] = None
    billable_amount: Optional[float] = None


class OrderResponse(BaseModel):
    """Schema for Order API responses."""
    id: int
    order_no: str
    product_ids: str
    billable_amount: str
    created_by: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
