from uuid import UUID

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from .models import RefreshToken, User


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

    async def save_refresh_token(self, user_id: UUID, token_hash: str) -> RefreshToken:
        token = RefreshToken(user_id=user_id, token_hash=token_hash)
        self.session.add(token)
        await self.session.commit()
        await self.session.refresh(token)
        return token

    async def get_refresh_token(self, token_hash: str) -> RefreshToken | None:
        result = await self.session.execute(
            select(RefreshToken).where(RefreshToken.token_hash == token_hash)
        )
        return result.scalar_one_or_none()

    async def deactivate_refresh_token(self, token_hash: str) -> None:
        token = await self.get_refresh_token(token_hash)
        if token is not None:
            token.is_active = False
            await self.session.commit()

    async def delete_all_refresh_tokens(self, user_id: UUID) -> None:
        from sqlalchemy import delete

        await self.session.execute(
            delete(RefreshToken).where(RefreshToken.user_id == user_id)
        )
        await self.session.commit()
