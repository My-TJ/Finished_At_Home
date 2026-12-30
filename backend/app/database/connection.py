"""MongoDB connection and shared document helpers."""

import uuid
from datetime import datetime, timezone

from pymongo import MongoClient
from pymongo.database import Database

from ..core.config import settings

client = MongoClient(settings.mongo_url, tz_aware=True)


def get_db() -> Database:
    return client[settings.mongo_db]


def new_id() -> str:
    return str(uuid.uuid4())


def now() -> datetime:
    return datetime.now(timezone.utc)
