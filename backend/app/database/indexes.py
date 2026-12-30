"""Database index definitions."""

from pymongo import ASCENDING
from pymongo.database import Database


def ensure_indexes(db: Database) -> None:
    """Safe to run at every start. MongoDB refuses duplicates for us."""
    db.users.create_index("email", unique=True)
    # MongoDB deletes each logged-out token by itself once it has expired.
    db.revoked_tokens.create_index("expires_at", expireAfterSeconds=0)
    db.households.create_index("invite_code_hash", unique=True)
    db.members.create_index([("user_id", ASCENDING), ("household_id", ASCENDING)], unique=True)
    db.items.create_index([("household_id", ASCENDING), ("normalized_name", ASCENDING)], unique=True)

    # Only ONE active list line per item. Bought lines are not counted.
    db.requests.create_index("item_id", unique=True, partialFilterExpression={"active": True})
    db.requests.create_index([("household_id", ASCENDING), ("active", ASCENDING)])
    db.purchases.create_index("request_id", unique=True)
    db.purchases.create_index([("household_id", ASCENDING), ("bought_at", -1)])
