
import os
import certifi

from dotenv import load_dotenv
from pymongo import AsyncMongoClient

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")

client = None
database = None


async def connect_to_database():
    global client, database

    if not MONGODB_URL or not DATABASE_NAME:
        raise ValueError("Database configuration is missing")

    try:
        client = AsyncMongoClient(
            MONGODB_URL,
            tlsCAFile=certifi.where()
        )

        await client.admin.command("ping")

        database = client[DATABASE_NAME]

        print("Successfully connected to MongoDB Atlas!")

        await database.households.create_index("code", unique=True,)
        await database.houseHoldMembers.create_index(
            [
                ("household_id", 1),
                ("user_id", 1),
            ],
            unique=True,
        )

    except Exception as error:
        if client:
            await client.close()

        client = None
        database = None

        print(f"Database connection failed: {error}")
        raise


async def close_database_connection():
    global client, database

    if client:
        await client.close()

    client = None
    database = None

    print("MongoDB connection closed.")


def get_database():
    if database is None:
        raise RuntimeError("Database is not connected")

    return database
