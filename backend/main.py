
from contextlib import asynccontextmanager

from fastapi import FastAPI

from database.connection import (
    connect_to_database,
    close_database_connection
)
from routes.house_hold_member import router as house_hold_member_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Application startup
    await connect_to_database()

    yield

    # Application shutdown
    await close_database_connection()


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def root():
    return {
        "message": "Backend is running!"
    }

from routes.household import router as household_router

app.include_router(household_router, prefix="/api/v1")

app.include_router(
    house_hold_member_router,
    prefix="/api/v1",
)