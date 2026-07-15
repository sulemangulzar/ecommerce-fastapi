from uuid import UUID

from app.core.exceptions import InvalidCredentials, UserAlreadyExists, UserNotFound
from app.core.security import get_hash, verify_hash

from .models import User
from .repository import UserRepository
from .schemas import UserCreate, UserUpdate


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository: UserRepository = repository

    async def create(self, credentials: UserCreate):
        user_exists: User | None = await self.repository.get_user_by_email(
            credentials.email
        )
        if user_exists:
            raise UserAlreadyExists()

        pw_hash: str = get_hash(credentials.password)
        user_data = credentials.model_dump(exclude={"email", "password"})

        user = User(
            **user_data,
            email=str(credentials.email),
            hashed_password=pw_hash,
        )
        add_user: User = await self.repository.create(user)
        return add_user

    async def authenticate(self, email: str, password: str) -> User:
        user = await self.repository.get_user_by_email(email)
        if not user or not verify_hash(password, user.hashed_password):
            raise InvalidCredentials()
        return user

    async def get_by_id(self, user_id: UUID) -> User:
        user = await self.repository.get_user_by_id(user_id)
        if not user:
            raise UserNotFound()
        return user

    async def update(self, user_id: UUID, credentials: UserUpdate) -> User:
        user = await self.get_by_id(user_id)
        update_data = credentials.model_dump(exclude_unset=True)

        if "password" in update_data:
            update_data["hashed_password"] = get_hash(update_data.pop("password"))

        for field, value in update_data.items():
            setattr(user, field, value)

        updated_user = await self.repository.update_user(user)
        return updated_user

    async def delete(self, user_id: UUID):
        await self.get_by_id(user_id)
        return await self.repository.delete(user_id)
