from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models.product import Product
from models.user import User
from schemas.product import ProductCreate, ProductUpdate, ProductResponse
from auth.dependencies import get_current_user

router = APIRouter(prefix="/products", tags=["Products"])


# ─── CREATE ──────────────────────────────────────────────────────────

@router.post(
    "/",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
)
def create_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Create a new product. **Requires authentication.**

    The product will be linked to the authenticated user.
    """
    new_product = Product(
        **product_data.model_dump(),
        created_by=current_user.id,
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


# ─── READ ALL ────────────────────────────────────────────────────────

@router.get(
    "/",
    response_model=List[ProductResponse],
    summary="Get all products",
)
def get_all_products(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Retrieve all products with optional pagination.

    - **skip**: number of records to skip (default: 0)
    - **limit**: max number of records to return (default: 100)
    """
    products = db.query(Product).offset(skip).limit(limit).all()
    return products


# ─── READ ONE ────────────────────────────────────────────────────────

@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Get a product by ID",
)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a single product by its ID.

    Returns **404** if the product does not exist.
    """
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found",
        )
    return product


# ─── UPDATE ──────────────────────────────────────────────────────────

@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Update a product",
)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Update an existing product. **Requires authentication.**

    Only provide the fields you want to update. Fields not provided
    will remain unchanged.

    Returns **404** if the product does not exist.
    """
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found",
        )

    # Update only provided fields
    update_data = product_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)
    return product


# ─── DELETE ──────────────────────────────────────────────────────────

@router.delete(
    "/{product_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete a product",
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Delete a product by its ID. **Requires authentication.**

    Returns **404** if the product does not exist.
    """
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found",
        )

    db.delete(product)
    db.commit()

    return {"message": f"Product '{product.name}' (id: {product_id}) deleted successfully"}
