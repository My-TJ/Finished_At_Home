from fastapi import APIRouter, Depends, Header
from httpcore import request
from pymongo.database import Database
from .. import schemas, security, services
from ..db import get_db
from backend.app import db

router = APIRouter(tags=["shopping"])

@router.post("/requests")
def report(data: schemas.ReportIn, idempotency_key: str = Header(min_length=8, max_length=80), user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, data.household_id)
    return services.report(db, user, data.household_id, data.item_id, data.status, idempotency_key)

@router.patch("/requests/{request_id}")
def mark_bought(request_id: str, data: schemas.BuyIn, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    request = db.requests.find_one({"_id": request_id})
    if request is None:
        raise security.fail(404, "NOT_FOUND", "List entry not found.")
    security.require_member(db, user, request["household_id"], parent=True)
    return {"purchase_id": services.buy(db, user, request, data.price_fcfa, data.quantity)}

@router.get("/items/{item_id}/forecast")
def forecast(item_id: str, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    item = db.items.find_one({"_id": item_id})
    if item is None:
        raise security.fail(404, "ITEM_NOT_FOUND", "Item not found.")
    security.require_member(db, user, item["household_id"])
    return services.forecast(db, item_id)