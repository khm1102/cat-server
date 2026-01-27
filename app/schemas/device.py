from pydantic import BaseModel, Field


class DeviceRegisterRequest(BaseModel):
    serial_number: str = Field(..., alias="serialNumber")
    wifi_ssid: str = Field(..., alias="wifiSsid")
    wifi_password: str = Field(..., alias="wifiPassword")
    name: str | None = None  # 기기 이름 (선택)

    class Config:
        populate_by_name = True


class DeviceDto(BaseModel):
    id: int
    serial_number: str = Field(..., alias="serialNumber")
    name: str  # "거실 급식기"
    feeder_direction: int | None = Field(None, alias="feederDirection")  # 사료통 방향 (1 또는 2)
    is_online: bool = Field(..., alias="isOnline")
    last_seen_at: str | None = Field(None, alias="lastSeenAt")
    registered_at: str = Field(..., alias="registeredAt")

    class Config:
        from_attributes = True
        populate_by_name = True


class DeviceResponse(BaseModel):
    data: list[DeviceDto]


class SingleDeviceResponse(BaseModel):
    data: DeviceDto


class DeviceStatusDto(BaseModel):
    device_id: int = Field(..., alias="deviceId")
    timestamp: str
    is_online: bool = Field(..., alias="isOnline")
    last_detected_cat_id: int | None = Field(None, alias="lastDetectedCatId")
    last_detected_cat_name: str | None = Field(None, alias="lastDetectedCatName")
    current_weight: float | None = Field(None, alias="currentWeight")  # 현재 로드셀 무게 (kg)
    body_temperature: float | None = Field(None, alias="bodyTemperature")  # 감지된 체온
    is_feeding: bool = Field(..., alias="isFeeding")  # 현재 급식 중 여부

    class Config:
        populate_by_name = True


class DeviceStatusResponse(BaseModel):
    data: DeviceStatusDto
