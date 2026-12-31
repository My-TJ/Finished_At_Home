import re
import unicodedata

from pymongo.database import Database

from ..database.connection import new_id, now


def normalize(name: str) -> str:
    """
    Normalize an item name to make duplicate checking consistent.

    Example:
        "  Brown Rice  " -> "brown rice"
        "BROWN   RICE"   -> "brown rice"
    """
    name = unicodedata.normalize("NFKC", name)
    name = name.strip().lower()
    name = re.sub(r"\s+", " ", name)

    return name


def add_permanent_items(db: Database, household_id: str):
    """
    Add all active permanent household items to the current shopping cycle.

    Existing active shopping-list entries are not duplicated.
    """

    permanent_items = db.items.find({
        "household_id": household_id,
        "is_permanent": True,
        "active": {"$ne": False},
    })

    added_items = []

    for item in permanent_items:
        # Check whether this item is already in the current shopping list.
        existing = db.shopping_list.find_one({
            "household_id": household_id,
            "item_id": item["_id"],
            "active": True,
        })

        if existing:
            continue

        shopping_item = {
            "_id": new_id(),
            "household_id": household_id,
            "item_id": item["_id"],
            "name": item["name"],
            "quantity": 1,
            "status": "pending",
            "active": True,
            "created_at": now(),
        }

        db.shopping_list.insert_one(shopping_item)
        added_items.append(shopping_item["_id"])

    return added_items