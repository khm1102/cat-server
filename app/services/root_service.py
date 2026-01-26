from app.core.config import settings
from app.schemas.root import RootResponse


class RootService:
    @staticmethod
    async def get_root_message() -> RootResponse:
        return RootResponse(
            message="Hello! Welcome to Cat Server API",
            project=settings.PROJECT_NAME,
        )
