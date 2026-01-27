from typing import Annotated, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.depends.auth import get_current_user_id
from app.schemas.stats import (
    FeedingStatsResponse,
    WeightHistoryResponse,
    HealthAlertsResponse,
)
from app.services.stats_service import (
    get_feeding_stats,
    get_weight_history,
    get_health_alerts,
)

router: APIRouter = APIRouter()


@router.get("/feeding", response_model=FeedingStatsResponse)
async def get_feeding_stats_endpoint(
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
    period: str = Query(..., description="통계 기간: 'day', 'week', 'month'"),
    cat_id: Optional[int] = Query(None, alias="catId"),
) -> FeedingStatsResponse:
    return await get_feeding_stats(db, current_user_id, period, cat_id)


@router.get("/weight", response_model=WeightHistoryResponse)
async def get_weight_history_endpoint(
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
    cat_id: Optional[int] = Query(None, alias="catId"),
    period: str = Query("month", description="통계 기간: 'day', 'week', 'month'"),
) -> WeightHistoryResponse:
    return await get_weight_history(db, current_user_id, cat_id, period)


@router.get("/alerts", response_model=HealthAlertsResponse)
async def get_health_alerts_endpoint(
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> HealthAlertsResponse:
    return await get_health_alerts(db, current_user_id)
