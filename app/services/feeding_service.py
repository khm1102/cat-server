from datetime import datetime, date
from typing import Optional
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.cat import Cat
from app.models.feeding_session import FeedingSession
from app.schemas.feeding import (
    FeedingResponse,
    FeedingRecordResponse,
    ManualFeedRequest,
    TodayFeedingSummaryResponse,
    TodayFeedingSummaryDto,
)


async def get_today_summary(
    db: AsyncSession, user_id: str
) -> TodayFeedingSummaryResponse:
    cats_result = await db.execute(
        select(Cat).where(Cat.user_id == int(user_id))
    )
    cats = cats_result.scalars().all()
    
    if not cats:
        return TodayFeedingSummaryResponse(data=[])
    
    today = datetime.utcnow().date()
    today_start = datetime.combine(today, datetime.min.time())
    today_end = datetime.combine(today, datetime.max.time())
    
    summaries = []
    for cat in cats:
        feedings_result = await db.execute(
            select(FeedingSession)
            .where(
                FeedingSession.cat_id == cat.id,
                FeedingSession.timestamp >= today_start,
                FeedingSession.timestamp <= today_end
            )
            .order_by(FeedingSession.timestamp.desc())
        )
        feedings = feedings_result.scalars().all()
        
        today_amount = sum(f.amount_g for f in feedings)
        
        feeding_count = len(feedings)
        
        last_feeding_at = feedings[0].timestamp.isoformat() if feedings else None
        
        target_amount = cat.target_feeding_amount
        completion_percent = int((today_amount / target_amount * 100)) if target_amount > 0 else 0
        completion_percent = min(completion_percent, 100)
        
        summary = TodayFeedingSummaryDto(
            cat_id=cat.id,
            cat_name=cat.name,
            cat_color=cat.color,
            today_amount_g=today_amount,
            target_amount_g=target_amount,
            completion_percent=completion_percent,
            last_feeding_at=last_feeding_at,
            feeding_count=feeding_count
        )
        summaries.append(summary)
    
    return TodayFeedingSummaryResponse(data=summaries)


async def get_feeding_records(
    db: AsyncSession,
    user_id: str,
    cat_id: Optional[int] = None,
    from_date: Optional[str] = None,
    to_date: Optional[str] = None,
    limit: int = 50,
) -> FeedingResponse:
    return FeedingResponse(data=[])


async def manual_feed(
    db: AsyncSession, user_id: str, request: ManualFeedRequest
) -> FeedingRecordResponse:
    raise NotImplementedError


async def get_recent_feedings_by_cat(
    db: AsyncSession, user_id: str, cat_id: int, limit: int = 10
) -> FeedingResponse:
    return FeedingResponse(data=[])
