import time
from collections import defaultdict
from typing import Callable

from fastapi import Request, Response, status
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from app.core.config import settings


class RateLimitMiddleware(BaseHTTPMiddleware):

    def __init__(self, app, rate_limit_paths: list[str] | None = None):
        super().__init__(app)
        self.requests: dict[str, list[float]] = defaultdict(list)
        self.rate_limit = settings.RATE_LIMIT_PER_MINUTE
        self.window = 60
        self.rate_limit_paths = rate_limit_paths or [
            "/api/auth/login",
            "/api/auth/refresh",
        ]

    def _get_client_ip(self, request: Request) -> str:
        forwarded = request.headers.get("X-Forwarded-For")
        if forwarded:
            return forwarded.split(",")[0].strip()
        return request.client.host if request.client else "unknown"

    def _is_rate_limited_path(self, path: str) -> bool:
        return any(path.startswith(p) for p in self.rate_limit_paths)

    def _clean_old_requests(self, client_ip: str, current_time: float) -> None:
        cutoff = current_time - self.window
        self.requests[client_ip] = [
            req_time for req_time in self.requests[client_ip] if req_time > cutoff
        ]

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        if not self._is_rate_limited_path(request.url.path):
            return await call_next(request)

        client_ip = self._get_client_ip(request)
        current_time = time.time()

        self._clean_old_requests(client_ip, current_time)

        if len(self.requests[client_ip]) >= self.rate_limit:
            return JSONResponse(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                content={"detail": "Too many requests. Please try again later."},
            )

        self.requests[client_ip].append(current_time)
        return await call_next(request)
