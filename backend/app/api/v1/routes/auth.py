from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm

from app.api.deps import CurrentUserDep, UserServiceDep
from app.core.security import create_access_token
from app.modules.users.schemas import ReadUser, Token, UserCreate, UserUpdate

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=ReadUser, status_code=status.HTTP_201_CREATED)
async def register_user(credentials: UserCreate, user_service: UserServiceDep):
    return await user_service.create(credentials)


@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    user_service: UserServiceDep = Depends(),
):
    user = await user_service.authenticate(form_data.username, form_data.password)
    access_token = create_access_token(str(user.id))
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me", response_model=ReadUser)
async def read_current_user(current_user: CurrentUserDep):
    return current_user


@router.patch("/me", response_model=ReadUser)
async def update_current_user(
    credentials: UserUpdate,
    current_user: CurrentUserDep,
    user_service: UserServiceDep,
):
    return await user_service.update(current_user.id, credentials)


@router.delete("/me", status_code=status.HTTP_200_OK)
async def delete_current_user(
    current_user: CurrentUserDep, user_service: UserServiceDep
):
    return await user_service.delete(current_user.id)
