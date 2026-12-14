from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from slowapi import Limiter
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

app=FastAPI()
limiter=Limiter(key_func=get_remote_address)

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request:Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={
            "detail":" Rate limit exceeded: too many requests"
        }
    )

@app.get("/data")
@limiter.limit("5/minute")
def get_data(request:Request):
    return {
        "message": "rate limiter api fetched sucessfully"
    }