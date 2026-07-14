from typing import Annotated

from fastapi import Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from app.db.session import get_session
from app.modules.users.repository import UserRepository
from app.modules.users.service import UserService

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_user_service(session: AsyncSession):
    repository = UserRepository(session)
    return UserService(repository)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
