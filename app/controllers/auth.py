from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import EmailStr
from app.core.database import get_db
from app.dependencies.auth import get_current_user_id
from app.models.auth import (
    LoginRequest,
    PasswordChangeRequest,
    PasswordResetConfirmRequest,
    PasswordResetRequest,
    PasswordResetResponse,
    SignupRequest,
    SignupResponse,
    TokenResponse,
    UsernameRecoveryRequest,
    UsernameRecoveryResponse
)
from app.services.auth_service import (
    change_password,
    confirm_password_reset,
    login,
    recover_username,
    reset_password,
    signup
)

router: APIRouter = APIRouter()


@router.post("/signup", response_model=SignupResponse, status_code=201)
async def signup_endpoint(
    request: SignupRequest,
    db: Annotated[AsyncSession, Depends(get_db)]
) -> SignupResponse:
    result = await signup(db, request)
    return SignupResponse(**result)


@router.post("/login", response_model=TokenResponse)
async def login_endpoint(
    request: LoginRequest,
    db: Annotated[AsyncSession, Depends(get_db)]
) -> TokenResponse:
    return await login(db, request)


@router.post("/password/reset", response_model=PasswordResetResponse)
async def reset_password_endpoint(
    request: PasswordResetRequest,
    db: Annotated[AsyncSession, Depends(get_db)]
) -> PasswordResetResponse:
    result = await reset_password(db, request)
    return PasswordResetResponse(**result)


@router.post("/password/reset/confirm", response_model=PasswordResetResponse)
async def confirm_password_reset_endpoint(
    request: PasswordResetConfirmRequest,
    db: Annotated[AsyncSession, Depends(get_db)]
) -> PasswordResetResponse:
    result = await confirm_password_reset(db, request)
    return PasswordResetResponse(**result)


@router.patch("/password", response_model=PasswordResetResponse)
async def change_password_endpoint(
    request: PasswordChangeRequest,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)]
) -> PasswordResetResponse:
    result = await change_password(db, current_user_id, request)
    return PasswordResetResponse(**result)


@router.get("/username/recovery", response_model=UsernameRecoveryResponse)
async def recover_username_endpoint(
    email: Annotated[str, Query()],
    db: Annotated[AsyncSession, Depends(get_db)]
) -> UsernameRecoveryResponse:
    from app.models.auth import UsernameRecoveryRequest
    request = UsernameRecoveryRequest(email=EmailStr(email))
    result = await recover_username(db, request)
    return UsernameRecoveryResponse(**result)
