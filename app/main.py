from contextlib import asynccontextmanager

from uvicorn import run
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.controllers import api_router, root_router
from app.core.config import settings
from app.core.database import init_db
from app.core.logging import logger
from app.exceptions import (
    CustomHTTPException,
    custom_exception_handler,
    general_exception_handler,
    http_exception_handler,
    validation_exception_handler
)
from app.middlewares.logging import LoggingMiddleware
from app.middlewares.rate_limit import RateLimitMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    logger.info("데이터베이스 테이블 생성 완료")
    yield
    logger.info("애플리케이션 종료")


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_PREFIX}/openapi.json",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(RateLimitMiddleware)
app.add_middleware(LoggingMiddleware)

app.add_exception_handler(CustomHTTPException, custom_exception_handler)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)

app.include_router(root_router)

app.include_router(api_router, prefix=settings.API_PREFIX)

logger.info("서버 시작")

if __name__ == "__main__":
    run(app, host="0.0.0.0", port=8000)
