from uuid import UUID

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from .models import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user: User) -> User:
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def get_user_by_email(self, email: str) -> User | None:
        result = await self.session.exec(select(User).where(User.email == email))
        user: User | None = result.first()
        return user

    async def get_user_by_id(self, id: UUID) -> User | None:
        result = await self.session.exec(select(User).where(User.id == id))
        user: User | None = result.first()
        return user

    async def update_user(self, user_data: User) -> User:
        self.session.add(user_data)
        await self.session.commit()
        await self.session.refresh(user_data)
        return user_data

    async def delete(self, id: UUID):
        result = await self.session.exec(select(User).where(User.id == id))
        user = result.first()
        await self.session.delete(user)
        await self.session.commit()
        return {"message": "User Deleted Successfully!"}
