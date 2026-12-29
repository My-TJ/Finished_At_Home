"""Business rules. No HTTP details live here except raising a clear error."""
import statistics
from datetime import timedelta
from pymongo import ReturnDocument
from pymongo.database import Database
from pymongo.errors import DuplicateKeyError
from .db import client, new_id, now
from .security import fail

def normalize(name: str) -> str:
    return " ".join(name.split()).casefold()

def entry(db: Database, request: dict) -> dict|None:
    item = db.items.find_one({"_id": request["item_id"]})
    ids = [r["user_id"] for r in request["reports"]]
    names = {u["_id"]: u["name"] for u in db.users.find({"_id": {"$in": ids}}, {"name": 1})}
    if item is not None:
        return {
            "request_id": request["_id"],
            "item_id": item["_id"],
            "name": item["name"],
            "status": request["status"],
            "is_permanent": item["is_permanent"],
            "usual_price_fcfa": item["usual_price_fcfa"],
            "reports": [
                {
                    "by": names[r["user_id"]], "status": r["status"], "at": r["at"].isoformat()
                } 
            for r in request["reports"]
            ],
        }
    
def new_request(household_id: str, item_id: str, status: str, reports: list) -> dict:
    return {"_id": new_id(), "household_id": household_id, "item_id": item_id,
"status": status, "active": True, "reports": reports, "created_at": now()}

def report(db: Database, user: dict, household_id: str, item_id: str, status: str, key: str) -> dict:

    if db.items.find_one({"_id": item_id, "household_id": household_id}) is None:
        raise fail(404, "ITEM_NOT_FOUND", "Item not found.")
    
    same_tap = {"$elemMatch": {"user_id": user["_id"], "key": key}}
    event = {"user_id": user["_id"], "status": status, "key": key, "at": now()}
    change = {"$push": {"reports": event}}
    if status == "finished":
        change["$set"] = {"status": "finished"} # only ever escalate
    for _ in range(3):
    # Same key as before means the phone is retrying: change nothing.
        old = db.requests.find_one({"item_id": item_id, "reports": same_tap})
        if old:
            return entry(db, old)
    # Merge into the active line in ONE atomic step.
    line = db.requests.find_one_and_update(
{"item_id": item_id, "active": True, "reports": {"$not": same_tap}},
change, return_document=ReturnDocument.AFTER,)
    if line:
        return entry(db, line)
    line = new_request(household_id, item_id, status, [event])
    try:
        db.requests.insert_one(line)
        return entry(db, line)
    except DuplicateKeyError:
        ... # someone created the line a moment ago: go round and merge
        raise fail(409, "CONFLICT", "The list is busy. Try again.")

def buy(db: Database, user: dict, request: dict, price: int, quantity: int) -> str:
    purchase_id = new_id()

    def work(session):
        line = db.requests.find_one_and_update({"_id": request["_id"], "active": True}, {"$set": {"active": False, "status": "bought", "resolved_at": now()}}, session=session,)
        if line is None:
            raise fail(409, "ALREADY_BOUGHT", "This item was already bought.")
        db.purchases.insert_one(
        {"_id": purchase_id, "household_id": line["household_id"], "item_id": line["item_id"], "request_id": line["_id"], "quantity": quantity, "price_fcfa": price, "recorded_by": user["_id"], "bought_at": now()}, session=session,
)
        db.items.update_one({"_id": line["item_id"]}, {"$set": {"usual_price_fcfa": price // quantity}}, session=session)
    with client.start_session() as session:
        session.with_transaction(work) # all three writes happen, or none
    return purchase_id

def add_permanent_items(db: Database, household_id: str) -> int:
    added = 0
    for item in db.items.find({"household_id": household_id, "is_permanent": True}):
        try:
            db.requests.insert_one(new_request(household_id, item["_id"], "finished", []))
            added += 1
        except DuplicateKeyError:
            pass # already on the list
    return added

def forecast(db: Database, item_id: str) -> dict:
    dates = [p["bought_at"] for p in db.purchases.find({"item_id": item_id}).sort("bought_at")]
    gaps = [(b - a).total_seconds() / 86400 for a, b in zip(dates, dates[1:])]
    if len(gaps) < 2:
        return {"enough_history": False, "next_needed": None}
    days = statistics.median(gaps)
    return {
"enough_history": True,
"every_days": round(days, 1),
"next_needed": (dates[-1] + timedelta(days=days)).date().isoformat(),
}   