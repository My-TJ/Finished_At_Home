"""Business rules for shopping requests and purchases."""

import statistics
from datetime import timedelta

from pymongo import ReturnDocument
from pymongo.database import Database
from pymongo.errors import DuplicateKeyError

from ..core.security import fail
from ..database.connection import client, new_id, now


def normalize(name: str) -> str:
    return " ".join(name.split()).casefold()


def entry(db: Database, request: dict) -> dict:
    item = db.items.find_one({"_id": request["item_id"]})
    if item is None:
        raise fail(404, "ITEM_NOT_FOUND", "The requested item no longer exists.")

    ids = [report["user_id"] for report in request.get("reports", [])]
    names = {u["_id"]: u["name"] for u in db.users.find({"_id": {"$in": ids}}, {"name": 1})}

    return {
        "request_id": request["_id"],
        "item_id": item["_id"],
        "name": item["name"],
        "status": request["status"],
        "is_permanent": item["is_permanent"],
        "usual_price_fcfa": item.get("usual_price_fcfa"),
        "reports": [
            {
                "by": names.get(report["user_id"], "Former member"),
                "status": report["status"],
                "at": report["at"].isoformat(),
            }
            for report in request.get("reports", [])
        ],
    }


def new_request(household_id: str, item_id: str, status: str, reports: list) -> dict:
    return {
        "_id": new_id(),
        "household_id": household_id,
        "item_id": item_id,
        "status": status,
        "active": True,
        "reports": reports,
        "created_at": now(),
        "updated_at": now(),
    }


def report(db: Database, user: dict, household_id: str, item_id: str, status: str, key: str) -> dict:
    item = db.items.find_one({"_id": item_id, "household_id": household_id, "active": {"$ne": False}})
    if item is None:
        raise fail(404, "ITEM_NOT_FOUND", "Item not found in this household.")

    same_tap = {"$elemMatch": {"user_id": user["_id"], "key": key}}

    # Repeated taps and retries for the same idempotency key return the existing line.
    existing = db.requests.find_one({"item_id": item_id, "household_id": household_id, "active": True, "reports": same_tap})
    if existing:
        return entry(db, existing)

    event = {"user_id": user["_id"], "status": status, "key": key, "at": now()}
    update = {"$push": {"reports": event}, "$set": {"updated_at": now()}}
    if status == "finished":
        update["$set"]["status"] = "finished"

    active = db.requests.find_one_and_update(
        {"item_id": item_id, "household_id": household_id, "active": True},
        update,
        return_document=ReturnDocument.AFTER,
    )
    if active:
        return entry(db, active)

    created = new_request(household_id, item_id, status, [event])
    try:
        db.requests.insert_one(created)
        return entry(db, created)
    except DuplicateKeyError:
        # A concurrent request may have created the same active line. Merge once and retry safely.
        active = db.requests.find_one_and_update(
            {"item_id": item_id, "household_id": household_id, "active": True},
            update,
            return_document=ReturnDocument.AFTER,
        )
        if active:
            return entry(db, active)
        raise fail(409, "CONFLICT", "The shopping list changed concurrently. Try again.")


def buy(db: Database, user: dict, request: dict, price: int, quantity: int) -> str:
    purchase_id = new_id()

    def work(session):
        line = db.requests.find_one_and_update(
            {"_id": request["_id"], "active": True},
            {"$set": {"active": False, "status": "bought", "resolved_at": now(), "updated_at": now()}},
            session=session,
        )
        if line is None:
            raise fail(409, "ALREADY_BOUGHT", "This item was already bought.")

        db.purchases.insert_one(
            {
                "_id": purchase_id,
                "household_id": line["household_id"],
                "item_id": line["item_id"],
                "request_id": line["_id"],
                "quantity": quantity,
                "price_fcfa": price,
                "recorded_by": user["_id"],
                "bought_at": now(),
            },
            session=session,
        )
        db.items.update_one(
            {"_id": line["item_id"]},
            {"$set": {"usual_price_fcfa": price // quantity, "updated_at": now()}},
            session=session,
        )

    with client.start_session() as session:
        session.with_transaction(work)

    return purchase_id


def add_permanent_items(db: Database, household_id: str) -> int:
    added = 0
    for item in db.items.find({"household_id": household_id, "is_permanent": True, "active": {"$ne": False}}):
        try:
            db.requests.insert_one(new_request(household_id, item["_id"], "finished", []))
            added += 1
        except DuplicateKeyError:
            pass
    return added


def forecast(db: Database, item_id: str) -> dict:
    """OPTIONAL PLACEHOLDER: estimate supply needs only after sufficient purchase history exists."""
    dates = [purchase["bought_at"] for purchase in db.purchases.find({"item_id": item_id}).sort("bought_at")]
    gaps = [(later - earlier).total_seconds() / 86400 for earlier, later in zip(dates, dates[1:])]
    if len(gaps) < 2:
        return {"enough_history": False, "next_needed": None}

    days = statistics.median(gaps)
    return {
        "enough_history": True,
        "every_days": round(days, 1),
        "next_needed": (dates[-1] + timedelta(days=days)).date().isoformat(),
    }
