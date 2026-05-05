from collections import defaultdict
from datetime import UTC, datetime

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from backend.app.config import Settings


def _split_csv(raw: str) -> list[str]:
    return [item.strip() for item in raw.split(",") if item.strip()]


class SecurityMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, settings: Settings):
        super().__init__(app)
        self.settings = settings
        self.allowed_hosts = set(_split_csv(settings.allowed_hosts))
        self.request_counters: dict[tuple[str, str], int] = defaultdict(int)

    async def dispatch(self, request: Request, call_next):
        host_header = request.headers.get("host", "")
        host = host_header.split(":", 1)[0]
        if self.allowed_hosts and host and host not in self.allowed_hosts:
            return JSONResponse(status_code=400, content={"detail": f"Host not allowed: {host}"})

        content_length = request.headers.get("content-length")
        if content_length:
            try:
                parsed_length = int(content_length)
            except ValueError:
                return JSONResponse(status_code=400, content={"detail": "Invalid content-length header"})

            if parsed_length > self.settings.max_request_bytes:
                return JSONResponse(status_code=413, content={"detail": "Request too large"})

        minute_bucket = datetime.now(UTC).strftime("%Y%m%d%H%M")
        client = request.client.host if request.client else "unknown"
        key = (client, minute_bucket)
        self.request_counters[key] += 1
        if self.request_counters[key] > self.settings.rate_limit_per_minute:
            return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})

        if self.settings.api_key and request.url.path in {"/run"}:
            provided = request.headers.get("x-api-key", "")
            if provided != self.settings.api_key:
                return JSONResponse(status_code=401, content={"detail": "Invalid API key"})

        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        return response
