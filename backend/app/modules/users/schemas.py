from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr

from app.modules.users.models import UserRole


class ReadUser(BaseModel):
    id: UUID
    first_name: str
    last_name: str | None = None
    email: EmailStr
    is_active: bool
    is_verified: bool
    role: UserRole
    created_at: datetime


class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str


class UserUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    password: str | None = None


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
