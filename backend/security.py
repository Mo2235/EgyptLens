import logging, os, secrets, time
from collections import defaultdict, deque
from fastapi import Depends, HTTPException, Request
from fastapi.responses import JSONResponse

PROD = os.getenv("ENV") == "production"
SECRET = os.getenv("SECRET_KEY", "")
if PROD and len(SECRET) < 32:
    raise RuntimeError("SECRET_KEY (32+ chars) is required in production")
SECRET = SECRET or secrets.token_hex(32)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("egyptlens")

# عداد في الذاكرة: يكفي لسيرفر واحد
hits = defaultdict(deque)

def limit(count, seconds):
    def check(request: Request):
        ip = request.client.host if request.client else "?"
        q, t = hits[(ip, request.scope["route"].path)], time.monotonic()
        while q and t - q[0] > seconds:
            q.popleft()
        if len(q) >= count:
            log.warning("rate_limited ip=%s path=%s", ip, request.url.path)
            raise HTTPException(429, "Too many requests")
        q.append(t)
    return Depends(check)

def setup(app):
    @app.middleware("http")
    async def guard(request: Request, call_next):
        size = request.headers.get("content-length", "0")
        if not size.isdigit() or int(size) > 9_000_000:
            return JSONResponse({"detail": "Request too large"}, 413)
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Cache-Control"] = "no-store"
        if PROD:
            response.headers["Strict-Transport-Security"] = "max-age=31536000"
            response.headers["Content-Security-Policy"] = (
                "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; "
                "connect-src 'self'; img-src blob:" if request.url.path == "/" else "default-src 'none'")
        return response
