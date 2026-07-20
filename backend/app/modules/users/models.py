from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4

from pydantic import EmailStr
from sqlalchemy import Column, DateTime, String, func
from sqlmodel import Field, SQLModel


class UserRole(str, Enum):
    USER = "user"
    SELLER = "seller"
    ADMIN = "admin"


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: UUID = Field(default_factory=uuid4, primary_key=True)

    first_name: str = Field(
        min_length=1,
        max_length=100,
        sa_column=Column(String(100), nullable=False),
    )
    last_name: str | None = Field(
        default=None,
        max_length=100,
        sa_column=Column(String(100), nullable=True),
    )

    email: EmailStr = Field(
        sa_column=Column(String(320), nullable=False, unique=True, index=True)
    )

    hashed_password: str = Field(sa_column=Column(String(255), nullable=False))

    is_active: bool = Field(default=True, nullable=False)
    is_verified: bool = Field(default=False, nullable=False)

    role: UserRole = Field(
        default=UserRole.USER, sa_column=Column(String(20), nullable=False)
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(
            DateTime(timezone=True),
            nullable=False,
            server_default=func.now(),
        ),
    )

    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(
            DateTime(timezone=True),
            nullable=False,
            server_default=func.now(),
            onupdate=func.now(),
        ),
    )


class RefreshToken(SQLModel, table=True):
    __tablename__ = "refresh_tokens"

    id: UUID = Field(primary_key=True, nullable=False, default_factory=uuid4)
    user_id: UUID = Field(foreign_key="users.id", nullable=False)
    token_hash: str = Field(nullable=False)
    is_active: bool = Field(nullable=False)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(
            DateTime(timezone=True),
            nullable=False,
            server_default=func.now(),
        ),
    )
