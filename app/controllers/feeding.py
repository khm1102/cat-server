from typing import Annotated, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.depends.auth import get_current_user_id
from app.schemas.feeding import (
    FeedingResponse,
    FeedingRecordResponse,
    ManualFeedRequest,
    TodayFeedingSummaryResponse,
)
from app.services.feeding_service import (
    get_today_summary,
    get_feeding_records,
    manual_feed,
    get_recent_feedings_by_cat,
)

router: APIRouter = APIRouter()


@router.get("/today", response_model=TodayFeedingSummaryResponse)
async def get_today_summary_endpoint(
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> TodayFeedingSummaryResponse:
    return await get_today_summary(db, current_user_id)


@router.get("/records", response_model=FeedingResponse)
async def get_feeding_records_endpoint(
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
    cat_id: Optional[int] = Query(None, alias="catId"),
    from_date: Optional[str] = Query(None, alias="from"),
    to_date: Optional[str] = Query(None, alias="to"),
    limit: int = Query(50, ge=1, le=100),
) -> FeedingResponse:
    return await get_feeding_records(
        db, current_user_id, cat_id=cat_id, from_date=from_date, to_date=to_date, limit=limit
    )


@router.post("/manual", response_model=FeedingRecordResponse)
async def manual_feed_endpoint(
    request: ManualFeedRequest,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> FeedingRecordResponse:
    return await manual_feed(db, current_user_id, request)


@router.get("/cats/{cat_id}/recent", response_model=FeedingResponse)
async def get_recent_feedings_by_cat_endpoint(
    cat_id: int,
    current_user_id: Annotated[str, Depends(get_current_user_id)],
    db: Annotated[AsyncSession, Depends(get_db)],
    limit: int = Query(10, ge=1, le=50),
) -> FeedingResponse:
    return await get_recent_feedings_by_cat(db, current_user_id, cat_id, limit)
