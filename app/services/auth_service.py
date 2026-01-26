from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import (
    create_access_token,
    create_refresh_token,
    get_password_hash,
    verify_password,
    verify_token,
)
from app.exceptions.http import (
    BadRequestException,
    NotFoundException,
    UnauthorizedException,
)
from app.models.user import User
from app.schemas.auth import (
    LoginRequest,
    RefreshTokenRequest,
    SignupRequest,
    TokenResponse,
    UserResponse,
)


async def refresh_tokens(db: AsyncSession, request: RefreshTokenRequest) -> TokenResponse:
    user_id = verify_token(request.refresh_token, token_type="refresh")

    if not user_id:
        raise UnauthorizedException("Invalid or expired refresh token")

    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalar_one_or_none()

    if not user:
        raise NotFoundException("User not found")

    if not user.is_active:
        raise UnauthorizedException("Account is deactivated")

    if user.refresh_token != request.refresh_token:
        raise UnauthorizedException("Invalid refresh token")

    new_access_token = create_access_token(subject=str(user.id))
    new_refresh_token = create_refresh_token(subject=str(user.id))

    user.refresh_token = new_refresh_token
    await db.commit()

    return TokenResponse(access_token=new_access_token, refresh_token=new_refresh_token)


async def logout(db: AsyncSession, user_id: str) -> dict:
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalar_one_or_none()

    if not user:
        raise NotFoundException("User not found")

    user.refresh_token = None
    await db.commit()

    return {"message": "Successfully logged out"}


async def get_current_user(db: AsyncSession, user_id: str) -> UserResponse:
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalar_one_or_none()

    if not user:
        raise NotFoundException("User not found")

    return UserResponse.model_validate(user)


async def signup(db: AsyncSession, request: SignupRequest) -> TokenResponse:
    result = await db.execute(select(User).where(User.email == request.email))
    existing_user = result.scalar_one_or_none()

    if existing_user:
        raise BadRequestException("Email already registered")

    hashed_password = get_password_hash(request.password)
    user = User(
        email=request.email,
        username=request.username,
        hashed_password=hashed_password,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    access_token = create_access_token(subject=str(user.id))
    refresh_token = create_refresh_token(subject=str(user.id))

    user.refresh_token = refresh_token
    await db.commit()

    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


async def login(db: AsyncSession, request: LoginRequest) -> TokenResponse:
    result = await db.execute(select(User).where(User.email == request.email))
    user = result.scalar_one_or_none()

    if not user:
        raise UnauthorizedException("Invalid email or password")

    if not user.hashed_password:
        raise UnauthorizedException("Password not set. Please reset password.")

    if not verify_password(request.password, user.hashed_password):
        raise UnauthorizedException("Invalid email or password")

    if not user.is_active:
        raise UnauthorizedException("Account is deactivated")

    access_token = create_access_token(subject=str(user.id))
    refresh_token = create_refresh_token(subject=str(user.id))

    user.refresh_token = refresh_token
    await db.commit()

    return TokenResponse(access_token=access_token, refresh_token=refresh_token)
