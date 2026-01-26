from app.schemas.health import HealthResponse


class HealthService:
    @staticmethod
    async def check_health() -> HealthResponse:
        return HealthResponse(
            status="okay!",
            message="몰?루"
        )
