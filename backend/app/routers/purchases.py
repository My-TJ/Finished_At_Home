from fastapi import APIRouter, Depends, Query
from pymongo.database import Database

from ..core import security
from ..database.connection import get_db

router = APIRouter(tags=["purchases"])


@router.get("/households/{household_id}/purchases")
def purchases(
    household_id: str,
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: dict = Depends(security.current_user),
    db: Database = Depends(get_db),
):
    security.require_member(db, user, household_id)
    rows = list(db.purchases.find({"household_id": household_id}).sort("bought_at", -1).skip(offset).limit(limit))
    ids = [p["item_id"] for p in rows]
    names = {i["_id"]: i["name"] for i in db.items.find({"_id": {"$in": ids}})}
    recorders = {
        u["_id"]: u["name"]
        for u in db.users.find({"_id": {"$in": [p["recorded_by"] for p in rows]}}, {"name": 1})
    }
    return [
        {
            "name": names.get(p["item_id"], "Unknown item"),
            "quantity": p["quantity"],
            "price_fcfa": p["price_fcfa"],
            "bought_at": p["bought_at"].isoformat(),
            "recorded_by": recorders.get(p["recorded_by"], "Former member"),
        }
        for p in rows
    ]


@router.get("/households/{household_id}/report")
def report(household_id: str, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, household_id)
    rows = db.purchases.aggregate(
        [
            {"$match": {"household_id": household_id}},
            {"$group": {"_id": "$item_id", "times": {"$sum": 1}, "total": {"$sum": "$price_fcfa"}}},
            {"$lookup": {"from": "items", "localField": "_id", "foreignField": "_id", "as": "item"}},
            {"$sort": {"times": -1}},
        ]
    )
    return [
        {
            "name": r["item"][0]["name"] if r["item"] else "Unknown item",
            "times_bought": r["times"],
            "total_fcfa": r["total"],
        }
        for r in rows
    ]
