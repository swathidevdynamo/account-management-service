import uuid
import time
import structlog
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


class RequestContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))

        structlog.contextvars.clear_contextvars()
        structlog.contextvars.bind_contextvars(
            request_id=request_id,
            path=request.url.path,
            method=request.method,
        )

        log = structlog.get_logger("http")

        start = time.perf_counter()
        try:
            response = await call_next(request)
            duration = (time.perf_counter() - start) * 1000

            log.info(
                "request.completed",
                status_code=response.status_code,
                duration_ms=round(duration, 2),
            )

            if duration > 1000:
                log.warning("request.slow", duration_ms = round(duration, 2))

            response.headers["X-Request-ID"] = request_id
            return response
        
        except Exception:
            log.error("request.failed", exc_info=True)
            raise