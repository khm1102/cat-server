from typing import Annotated

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import create_access_token, get_password_hash, verify_password
from app.exceptions.http import (
    BadRequestException,
    NotFoundException,
    UnauthorizedException
)
from app.models.auth import (
    LoginRequest,
    PasswordChangeRequest,
    PasswordResetConfirmRequest,
    PasswordResetRequest,
    SignupRequest,
    TokenResponse,
    UsernameRecoveryRequest
)
from app.models.user import User
from datetime import timedelta
from jose import jwt
from app.core.config import settings


async def signup(db: AsyncSession, request: SignupRequest) -> dict:
    result = await db.execute(select(User).where(User.email == request.email))
    existing_user = result.scalar_one_or_none()

    if existing_user:
        raise BadRequestException("Email already registered")

    hashed_password = get_password_hash(request.password)

    new_user = User(
        email=request.email,
        username=request.username,
        hashed_password=hashed_password
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    return {
        "message": "User registered successfully",
        "user_id": str(new_user.id)
    }


async def login(db: AsyncSession, request: LoginRequest) -> TokenResponse:
    result = await db.execute(select(User).where(User.email == request.email))
    user = result.scalar_one_or_none()

    if not user:
        raise UnauthorizedException("Invalid email or password")

    if not verify_password(request.password, user.hashed_password):
        raise UnauthorizedException("Invalid email or password")

    access_token = create_access_token(subject=str(user.id))

    return TokenResponse(access_token=access_token)


async def reset_password(db: AsyncSession, request: PasswordResetRequest) -> dict:
    result = await db.execute(select(User).where(User.email == request.email))
    user = result.scalar_one_or_none()

    if not user:
        raise NotFoundException("User not found with this email")

    reset_token = create_access_token(subject=str(user.id), expires_delta=timedelta(hours=1))

    return {
        "message": "Password reset email sent (token: " + reset_token[:20] + "...)"
    }


async def confirm_password_reset(db: AsyncSession, request: PasswordResetConfirmRequest) -> dict:
    try:

        payload = jwt.decode(request.token, settings.SECRET_KEY, algorithms=["HS256"])
        user_id = payload.get("sub")

        if not user_id:
            raise BadRequestException("Invalid reset token")

        result = await db.execute(select(User).where(User.id == int(user_id)))
        user = result.scalar_one_or_none()

        if not user:
            raise NotFoundException("User not found")

        user.hashed_password = get_password_hash(request.new_password)
        await db.commit()

        return {
            "message": "Password reset successfully"
        }
    except jwt.JWTError:
        raise BadRequestException("Invalid reset token")


async def change_password(db: AsyncSession, user_id: str, request: PasswordChangeRequest) -> dict:
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalar_one_or_none()

    if not user:
        raise NotFoundException("User not found")

    if not verify_password(request.current_password, user.hashed_password):
        raise UnauthorizedException("Current password is incorrect")

    user.hashed_password = get_password_hash(request.new_password)
    await db.commit()

    return {
        "message": "Password changed successfully"
    }


async def recover_username(db: AsyncSession, request: UsernameRecoveryRequest) -> dict:
    result = await db.execute(select(User).where(User.email == request.email))
    user = result.scalar_one_or_none()

    if not user:
        raise NotFoundException("User not found with this email")

    return {
        "message": f"Username recovery email sent (username: {user.username})"
    }
