from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pymongo.errors import DuplicateKeyError

from .database import ensure_indexes, get_db
from .routers import auth, households, items, purchases, requests


@asynccontextmanager
async def lifespan(_):
    ensure_indexes(get_db())
    yield


app = FastAPI(title="Finished at Home API", lifespan=lifespan)
for module in (auth, households, items, requests, purchases):
    app.include_router(module.router, prefix="/api/v1")


@app.exception_handler(HTTPException)
def http_error(_, exc: HTTPException):
    detail = exc.detail
    if not isinstance(detail, dict):
        detail = {"code": "HTTP_ERROR", "message": str(detail)}
    return JSONResponse({"error": detail}, status_code=exc.status_code, headers=exc.headers)


@app.exception_handler(DuplicateKeyError)
def conflict(_, exc):
    error = {"code": "CONFLICT", "message": "Someone changed this at the same time. Try again."}
    return JSONResponse({"error": error}, status_code=409)


@app.get("/health")
def health():
    return {"ok": True}
