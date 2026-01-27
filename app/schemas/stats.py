from pydantic import BaseModel, Field


class DailyStatsDto(BaseModel):
    date: str
    completion_percent: int = Field(..., alias="completionPercent")
    total_amount_g: int = Field(..., alias="totalAmountG")

    class Config:
        populate_by_name = True


class FeedingStatsDto(BaseModel):
    period: str  # "day", "week", "month"
    cat_id: int | None = Field(None, alias="catId")  # null이면 전체
    average_completion: float = Field(..., alias="averageCompletion")  # 평균 완료율
    total_feedings: int = Field(..., alias="totalFeedings")
    daily_data: list[DailyStatsDto] = Field(..., alias="dailyData")

    class Config:
        populate_by_name = True


class FeedingStatsResponse(BaseModel):
    data: FeedingStatsDto


class WeightDataPointDto(BaseModel):
    date: str
    weight: float


class WeightHistoryDto(BaseModel):
    cat_id: int = Field(..., alias="catId")
    cat_name: str = Field(..., alias="catName")
    data_points: list[WeightDataPointDto] = Field(..., alias="dataPoints")

    class Config:
        populate_by_name = True


class WeightHistoryResponse(BaseModel):
    data: list[WeightHistoryDto]


class HealthAlertDto(BaseModel):
    id: int
    cat_id: int | None = Field(None, alias="catId")
    cat_name: str | None = Field(None, alias="catName")
    message: str
    severity: str  # "info", "warning", "critical"
    alert_type: str = Field(..., alias="alertType")  # "low_feed", "weight_change", "feeding_decrease", etc.
    created_at: str = Field(..., alias="createdAt")
    is_read: bool = Field(..., alias="isRead")

    class Config:
        from_attributes = True
        populate_by_name = True


class HealthAlertsResponse(BaseModel):
    data: list[HealthAlertDto]
