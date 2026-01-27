from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.depends.auth import get_current_user_id
from app.schemas.device import (
    DeviceRegisterRequest,
    DeviceResponse,
    SingleDeviceResponse,
    DeviceStatusResponse,
)
from app.services.device_service import (
    get_devices,
    get_device,
    register_device,
    unregister_device,
    get_device_status,
)

router: APIRouter = APIRouter()


@router.get("", response_model=DeviceResponse)
async def get_devices_endpoint(
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> DeviceResponse:
    return await get_devices(db, current_user_id)


@router.get("/{id}", response_model=SingleDeviceResponse)
async def get_device_endpoint(
    id: int,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> SingleDeviceResponse:
    return await get_device(db, current_user_id, id)


@router.post("", response_model=SingleDeviceResponse)
async def register_device_endpoint(
    request: DeviceRegisterRequest,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> SingleDeviceResponse:
    return await register_device(db, current_user_id, request)


@router.delete("/{id}")
async def unregister_device_endpoint(
    id: int,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await unregister_device(db, current_user_id, id)


@router.get("/{id}/status", response_model=DeviceStatusResponse)
async def get_device_status_endpoint(
    id: int,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> DeviceStatusResponse:
    return await get_device_status(db, current_user_id, id)
