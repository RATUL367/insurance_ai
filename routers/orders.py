from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models.product import Product
from models.user import User
from models.order import Order
from schemas.order import OrderCreate, OrderUpdate, OrderResponse
from auth.dependencies import get_current_user
from services.emails import send_order_email, send_order_email_100_times

router = APIRouter(prefix="/orders", tags=["orders"])


# ─── CREATE ──────────────────────────────────────────────────────────

@router.post(
    "/",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new order",
)
async def create_order(
    order_data: OrderCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Create a new Order. **Requires authentication.**

    """
    new_order = Order(
        **order_data.model_dump(),
        created_by=current_user.id,
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    await send_order_email(
        to=current_user.email,
        order_id=new_order.id,
    )

    # background_tasks.add_task(send_order_email_100_times, to=current_user.email, order_id=new_order.id)


    return new_order


# ─── READ ALL ────────────────────────────────────────────────────────

@router.get(
    "/",
    response_model=List[OrderResponse],
    summary="Get all orders",
)
def get_all_orders(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Retrieve all orders with optional pagination.

    - **skip**: number of records to skip (default: 0)
    - **limit**: max number of records to return (default: 100)
    """
    orders = db.query(Order).offset(skip).limit(limit).all()
    return orders


# ─── READ ONE ────────────────────────────────────────────────────────

@router.get(
    "/{order_id}",
    response_model=OrderResponse,
    summary="Get a order by ID",
)
def get_order(order_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a single order by its ID.

    Returns **404** if the order does not exist.
    """
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order with id {order_id} not found",
        )
    return order


# ─── UPDATE ──────────────────────────────────────────────────────────

@router.put(
    "/{order_id}",
    response_model=OrderResponse,
    summary="Update a order",
)
def update_order(
    order_id: int,
    order_data: OrderUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Update an existing order. **Requires authentication.**

    Only provide the fields you want to update. Fields not provided
    will remain unchanged.

    Returns **404** if the order does not exist.
    """
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order with id {order_id} not found",
        )

    # Update only provided fields
    update_data = order_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(order, key, value)

    db.commit()
    db.refresh(order)
    return order


# ─── DELETE ──────────────────────────────────────────────────────────

@router.delete(
    "/{order_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete a product",
)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Delete a order by its ID. **Requires authentication.**

    Returns **404** if the order does not exist.
    """
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order with id {order_id} not found",
        )

    db.delete(order)
    db.commit()

    return {"message": f"Order '{order.name}' (id: {order_id}) deleted successfully"}
