from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


# ─── Request schemas ─────────────────────────────────────────────────

class UserCreate(BaseModel):
    """Schema for user registration."""
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    """Schema for user login."""
    username: str
    password: str


# ─── Response schemas ────────────────────────────────────────────────

class UserResponse(BaseModel):
    """Schema returned when exposing user data (never includes password)."""
    id: int
    username: str
    email: str
    is_active: bool
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class Token(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    token_type: str = "bearer"
