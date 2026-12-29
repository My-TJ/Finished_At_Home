"""The connection, the indexes (our database rules) and two small helpers."""
import uuid
from datetime import datetime, timezone
from pymongo import ASCENDING, MongoClient
from pymongo.database import Database
from .config import settings

client = MongoClient(settings.mongo_url, tz_aware=True)

def get_db() -> Database:
    return client[settings.mongo_db]

def new_id() -> str:
    return str(uuid.uuid4())

def now() -> datetime:
    return datetime.now(timezone.utc)

def ensure_indexes(db: Database) -> None:
    """Safe to run at every start. MongoDB refuses duplicates for us."""
    db.users.create_index("email", unique=True)
    db.households.create_index("invite_code_hash", unique=True)
    db.members.create_index([("user_id", ASCENDING), ("household_id", ASCENDING)], unique=True)
    db.items.create_index([("household_id", ASCENDING), ("normalized_name", ASCENDING)], unique=True)

    # Only ONE active list line per item. Bought lines are not counted.
    db.requests.create_index("item_id", unique=True, partialFilterExpression={"active": True})
    db.requests.create_index([("household_id", ASCENDING), ("active", ASCENDING)])
    db.purchases.create_index("request_id", unique=True)
    db.purchases.create_index([("household_id", ASCENDING), ("bought_at", ASCENDING)])