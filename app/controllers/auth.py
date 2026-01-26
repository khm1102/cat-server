from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.depends.auth import get_current_user_id
from app.schemas.auth import (
    LoginRequest,
    MessageResponse,
    RefreshTokenRequest,
    SignupRequest,
    TokenResponse,
    UserResponse,
)
from app.services.auth_service import (
    get_current_user,
    login,
    logout,
    refresh_tokens,
    signup,
)

router: APIRouter = APIRouter()


@router.post("/signup", response_model=TokenResponse)
async def signup_endpoint(
    request: SignupRequest,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> TokenResponse:
    return await signup(db, request)


@router.post("/login", response_model=TokenResponse)
async def login_endpoint(
    request: LoginRequest,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> TokenResponse:
    return await login(db, request)


@router.post("/refresh", response_model=TokenResponse)
async def refresh_endpoint(
    request: RefreshTokenRequest,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> TokenResponse:
    return await refresh_tokens(db, request)


@router.post("/logout", response_model=MessageResponse)
async def logout_endpoint(
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> MessageResponse:
    result = await logout(db, current_user_id)
    return MessageResponse(**result)


@router.get("/me", response_model=UserResponse)
async def get_me_endpoint(
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> UserResponse:
    return await get_current_user(db, current_user_id)
