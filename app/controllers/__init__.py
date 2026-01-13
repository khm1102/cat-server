from fastapi import APIRouter

from app.controllers import auth, health, root

api_router: APIRouter = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(health.router, prefix="/health", tags=["health"])

root_router: APIRouter = root.router

__all__ = ["api_router", "root_router"]
