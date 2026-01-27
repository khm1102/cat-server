from fastapi import APIRouter

from app.controllers import auth, cat, device, feeding, health, root, stats

api_router: APIRouter = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(cat.router, prefix="/cats", tags=["cats"])
api_router.include_router(device.router, prefix="/devices", tags=["devices"])
api_router.include_router(feeding.router, prefix="/feeding", tags=["feeding"])
api_router.include_router(stats.router, prefix="/stats", tags=["stats"])
api_router.include_router(health.router, prefix="/health", tags=["health"])

root_router: APIRouter = root.router

__all__ = ["api_router", "root_router"]
