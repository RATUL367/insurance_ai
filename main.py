from fastapi import FastAPI
from database import engine, Base

# Import all models so SQLAlchemy knows about them
from models.user import User
from models.product import Product
from models.order import Order

# Import routers
from routers.auth import router as auth_router
from routers.products import router as products_router
from routers.orders import router as orders_router

# ─── Create all tables ───────────────────────────────────────────────
Base.metadata.create_all(bind=engine)

# ─── App ─────────────────────────────────────────────────────────────
app = FastAPI(
    title="FastAPI CRUD & Auth",
    description="""
    A learning project demonstrating:
    - **CRUD operations** on Products
    - **JWT Authentication** with register/login
    - **Protected routes** using Bearer tokens
    """,
    version="1.0.0",
)

# ─── Register Routers ────────────────────────────────────────────────
app.include_router(auth_router)
app.include_router(products_router)
app.include_router(orders_router)


# ─── Root endpoint ───────────────────────────────────────────────────
@app.get("/", tags=["Root"])
def root():
    """Health check / welcome endpoint."""
    return {
        "message": "FastAPI CRUD & Auth API is running!",
        "docs": "/docs",
        "redoc": "/redoc",
    }
