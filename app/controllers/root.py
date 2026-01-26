from fastapi import APIRouter

from app.schemas.root import RootResponse
from app.services.root_service import RootService

router: APIRouter = APIRouter()


@router.get("/", response_model=RootResponse)
async def root() -> RootResponse:
    return await RootService.get_root_message()
