from datetime import datetime
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.device import Device
from app.models.feeding_session import FeedingSession
from app.models.cat import Cat
from app.schemas.device import (
    DeviceRegisterRequest,
    DeviceResponse,
    DeviceDto,
    SingleDeviceResponse,
    DeviceStatusResponse,
    DeviceStatusDto,
)


async def get_devices(db: AsyncSession, user_id: str) -> DeviceResponse:
    result = await db.execute(
        select(Device).where(Device.user_id == int(user_id))
    )
    devices = result.scalars().all()
    device_dtos = [
        DeviceDto(
            id=device.id,
            serialNumber=device.serial_number,
            name=device.name,
            feederDirection=device.feeder_direction,
            isOnline=device.is_online,
            lastSeenAt=device.last_seen_at.isoformat() if device.last_seen_at else None,
            registeredAt=device.registered_at.isoformat()
        )
        for device in devices
    ]
    return DeviceResponse(data=device_dtos)


async def get_device(db: AsyncSession, user_id: str, device_id: int) -> SingleDeviceResponse:
    result = await db.execute(
        select(Device).where(Device.id == device_id, Device.user_id == int(user_id))
    )
    device = result.scalar_one_or_none()
    if not device:
        from app.exceptions.http import NotFoundException
        raise NotFoundException("Device not found")
    
    device_dto = DeviceDto(
        id=device.id,
        serialNumber=device.serial_number,
        name=device.name,
        feederDirection=device.feeder_direction,
        isOnline=device.is_online,
        lastSeenAt=device.last_seen_at.isoformat() if device.last_seen_at else None,
        registeredAt=device.registered_at.isoformat()
    )
    return SingleDeviceResponse(data=device_dto)


async def register_device(
    db: AsyncSession, user_id: str, request: DeviceRegisterRequest
) -> SingleDeviceResponse:
    result = await db.execute(
        select(Device).where(Device.serial_number == request.serial_number)
    )
    existing = result.scalar_one_or_none()
    if existing:
        from app.exceptions.http import BadRequestException
        raise BadRequestException("Device with this serial number already exists")
    
    device = Device(
        user_id=int(user_id),
        serial_number=request.serial_number,
        name=request.name or f"기기 {request.serial_number}",
        is_online=True,
        last_seen_at=datetime.utcnow(),
        registered_at=datetime.utcnow()
    )
    db.add(device)
    await db.commit()
    await db.refresh(device)
    
    device_dto = DeviceDto(
        id=device.id,
        serialNumber=device.serial_number,
        name=device.name,
        feederDirection=device.feeder_direction,
        isOnline=device.is_online,
        lastSeenAt=device.last_seen_at.isoformat() if device.last_seen_at else None,
        registeredAt=device.registered_at.isoformat()
    )
    return SingleDeviceResponse(data=device_dto)


async def unregister_device(db: AsyncSession, user_id: str, device_id: int) -> None:
    result = await db.execute(
        select(Device).where(Device.id == device_id, Device.user_id == int(user_id))
    )
    device = result.scalar_one_or_none()
    if not device:
        from app.exceptions.http import NotFoundException
        raise NotFoundException("Device not found")
    await db.delete(device)
    await db.commit()


async def get_device_status(
    db: AsyncSession, user_id: str, device_id: int
) -> DeviceStatusResponse:
    result = await db.execute(
        select(Device).where(Device.id == device_id, Device.user_id == int(user_id))
    )
    device = result.scalar_one_or_none()
    if not device:
        from app.exceptions.http import NotFoundException
        raise NotFoundException("Device not found")
    
    latest_feeding = await db.execute(
        select(FeedingSession)
        .where(FeedingSession.device_id == device_id)
        .order_by(desc(FeedingSession.timestamp))
        .limit(1)
    )
    feeding = latest_feeding.scalar_one_or_none()
    
    last_detected_cat_id = None
    last_detected_cat_name = None
    if feeding:
        cat_result = await db.execute(
            select(Cat).where(Cat.id == feeding.cat_id)
        )
        cat = cat_result.scalar_one_or_none()
        if cat:
            last_detected_cat_id = cat.id
            last_detected_cat_name = cat.name
    
    status = DeviceStatusDto(
        deviceId=device.id,
        timestamp=datetime.utcnow().isoformat(),
        isOnline=device.is_online,
        lastDetectedCatId=last_detected_cat_id,
        lastDetectedCatName=last_detected_cat_name,
        currentWeight=None,
        bodyTemperature=feeding.body_temperature if feeding else None,
        isFeeding=False
    )
    return DeviceStatusResponse(data=status)
