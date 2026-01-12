from uvicorn import run
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.controllers import api_router, root_router
from app.core.config import settings
from app.core.logging import logger
from app.exceptions import (
    CustomHTTPException,
    custom_exception_handler,
    general_exception_handler,
    http_exception_handler,
    validation_exception_handler
)
from app.middlewares.logging import LoggingMiddleware

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_PREFIX}/openapi.json",
)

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
