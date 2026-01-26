from fastapi import APIRouter

from app.schemas.health import HealthResponse
from app.services.health_service import HealthService

router: APIRouter = APIRouter()


@router.get("/", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    return await HealthService.check_health()
