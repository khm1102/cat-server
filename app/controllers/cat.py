from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.depends.auth import get_current_user_id
from app.schemas.cat import (
    CatResponse,
    CreateCatRequest,
    SingleCatResponse,
    UpdateCatRequest,
)
from app.services.cat_service import (
    create_cat,
    delete_cat,
    get_cat,
    get_cats,
    update_cat,
)

router: APIRouter = APIRouter()


@router.get("", response_model=CatResponse)
async def get_cats_endpoint(
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> CatResponse:
    return await get_cats(db, current_user_id)


@router.get("/{id}", response_model=SingleCatResponse)
async def get_cat_endpoint(
    id: int,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> SingleCatResponse:
    return await get_cat(db, current_user_id, id)


@router.post("", response_model=SingleCatResponse)
async def create_cat_endpoint(
    request: CreateCatRequest,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> SingleCatResponse:
    return await create_cat(db, current_user_id, request)


@router.patch("/{id}", response_model=SingleCatResponse)
async def update_cat_endpoint(
    id: int,
    request: UpdateCatRequest,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> SingleCatResponse:
    return await update_cat(db, current_user_id, id, request)


@router.delete("/{id}")
async def delete_cat_endpoint(
    id: int,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await delete_cat(db, current_user_id, id)
