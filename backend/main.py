
from contextlib import asynccontextmanager

from fastapi import FastAPI

from database.connection import (
    connect_to_database,
    close_database_connection
)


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
