from pydantic import BaseModel, Field


class ManualFeedRequest(BaseModel):
    device_id: int = Field(..., alias="deviceId")
    cat_id: int | None = Field(None, alias="catId")  # 특정 고양이 지정 (선택, null이면 자동 감지)
    amount_g: int = Field(..., alias="amountG")  # 배출량 (g)

    class Config:
        populate_by_name = True


class FeedingRecordDto(BaseModel):
    id: int
    cat_id: int = Field(..., alias="catId")
    cat_name: str = Field(..., alias="catName")
    device_id: int = Field(..., alias="deviceId")
    amount_g: int = Field(..., alias="amountG")  # 섭취량 (g)
    duration_seconds: int | None = Field(None, alias="durationSeconds")  # 식사 시간 (초)
    body_temperature: float | None = Field(None, alias="bodyTemperature")  # 측정 체온
    weight_before: float | None = Field(None, alias="weightBefore")  # 식사 전 체중
    weight_after: float | None = Field(None, alias="weightAfter")  # 식사 후 체중
    timestamp: str
    feeding_type: str = Field(..., alias="feedingType")  # "scheduled", "manual", "auto_detected"

    class Config:
        from_attributes = True
        populate_by_name = True


class FeedingResponse(BaseModel):
    data: list[FeedingRecordDto]


class FeedingRecordResponse(BaseModel):
    data: FeedingRecordDto


class TodayFeedingSummaryDto(BaseModel):
    cat_id: int = Field(..., alias="catId")
    cat_name: str = Field(..., alias="catName")
    cat_color: str = Field(..., alias="catColor")
    today_amount_g: int = Field(..., alias="todayAmountG")  # 오늘 섭취량
    target_amount_g: int = Field(..., alias="targetAmountG")  # 목표량
    completion_percent: int = Field(..., alias="completionPercent")  # 완료율
    last_feeding_at: str | None = Field(None, alias="lastFeedingAt")
    feeding_count: int = Field(..., alias="feedingCount")  # 오늘 급식 횟수

    class Config:
        populate_by_name = True


class TodayFeedingSummaryResponse(BaseModel):
    data: list[TodayFeedingSummaryDto]
