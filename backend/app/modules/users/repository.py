from sqlmodel.ext.asyncio.session import AsyncSession

from .schemas import UserCreate


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user: UserCreate):
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
