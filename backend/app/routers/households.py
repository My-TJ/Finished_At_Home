import time
from collections import defaultdict

from fastapi import APIRouter, Depends, Query
from pymongo.database import Database
from pymongo.errors import DuplicateKeyError

from .. import schemas, security, services
from ..db import client, get_db, new_id, now


router = APIRouter(prefix="/households", tags=["households"])
attempts: dict[str, list[float]] = defaultdict(list)


def add_member(db, user_id: str, household_id: str, role: str, session=None) -> dict:
    member = {
        "_id": new_id(),
        "user_id": user_id,
        "household_id": household_id,
        "role": role,
        "joined_at": now(),
    }
    db.members.insert_one(member, session=session)
    return member


@router.get("")
def mine(user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    roles = {m["household_id"]: m["role"] for m in db.members.find({"user_id": user["_id"]})}
    homes = db.households.find({"_id": {"$in": list(roles)}})
    return [{"id": h["_id"], "name": h["name"], "role": roles[h["_id"]]} for h in homes]


@router.post("", status_code=201)
def create(data: schemas.HouseholdIn, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    code = security.new_invite_code()
    house = {"_id": new_id(), "name": data.name, "invite_code_hash": security.hash_code(code),
    "created_by": user["_id"], "created_at": now()}

    def work(session):
        db.households.insert_one(house, session=session)
        add_member(db, user["_id"], house["_id"], "parent", session)

    with client.start_session() as session:
        session.with_transaction(work)

    return {"id": house["_id"], "name": house["name"], "role": "parent", "invite_code": code}


@router.post("/join")
def join(
    data: schemas.JoinIn,
    user: dict = Depends(security.current_user),
    db: Database = Depends(get_db),
):
    recent = [t for t in attempts[user["_id"]] if time.time() - t < 600]
    if len(recent) >= 5:
        raise security.fail(429, "TOO_MANY_ATTEMPTS", "Wait ten minutes and try again.")
    attempts[user["_id"]] = recent + [time.time()]

    house = db.households.find_one({"invite_code_hash": security.hash_code(data.code)})
    if house is None:
        raise security.fail(404, "BAD_CODE", "This invitation code is not valid.")

    member = db.members.find_one({"user_id": user["_id"], "household_id": house["_id"]})
    if member is not None:
        raise security.fail(409, "ALREADY_MEMBER", "You are already a member of this household.")

    member = add_member(db, user["_id"], house["_id"], "child")
    return {"id": house["_id"], "name": house["name"], "role": member["role"]}


@router.post("/{household_id}/invite-code")
def rotate_code(household_id: str, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, household_id, parent=True)
    code = security.new_invite_code()
    db.households.update_one(
        {"_id": household_id},
        {"$set": {"invite_code_hash": security.hash_code(code), "updated_at": now()}},
    )
    return {"invite_code": code}


@router.get("/{household_id}/members")
def members(household_id: str, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, household_id)
    rows = list(db.members.find({"household_id": household_id}))
    ids = [m["user_id"] for m in rows]
    names = {u["_id"]: u["name"] for u in db.users.find({"_id": {"$in": ids}}, {"name": 1})}
    return [{"member_id": m["_id"], "name": names.get(m["user_id"], "Former member"), "role": m["role"]} for m in rows]


@router.patch("/{household_id}/members/{member_id}")
def change_role(
    household_id: str,
    member_id: str,
    data: schemas.RoleIn,
    user: dict = Depends(security.current_user),
    db: Database = Depends(get_db),
):
    me = security.require_member(db, user, household_id, parent=True)
    target = db.members.find_one({"_id": member_id, "household_id": household_id})
    if target is None:
        raise security.fail(404, "MEMBER_NOT_FOUND", "Member not found.")

    if member_id == me["_id"]:
        raise security.fail(409, "OWN_ROLE", "Ask another parent to change your role.")

    if target["role"] == "parent" and data.role == "child":
        parent_count = db.members.count_documents({"household_id": household_id, "role": "parent"})
        if parent_count <= 1:
            raise security.fail(409, "FINAL_PARENT", "This household must retain at least one parent.")

    db.members.update_one({"_id": member_id, "household_id": household_id}, {"$set": {"role": data.role}})
    return {"member_id": member_id, "role": data.role}


@router.delete("/{household_id}/members/{member_id}", status_code=501)
def remove_member_placeholder(household_id: str, member_id: str):
    """PLACEHOLDER: verify membership and enforce final-parent protection before removal."""
    raise security.fail(
        501,
        "NOT_IMPLEMENTED",
        "Membership removal is not implemented. Preserve history and protect the final parent.",
    )


@router.get("/{household_id}/items")
def items(household_id: str, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, household_id)
    rows = db.items.find({"household_id": household_id, "active": {"$ne": False}}).sort("name")
    return [{"id": i["_id"], "name": i["name"], "is_permanent": i["is_permanent"]} for i in rows]


@router.post("/{household_id}/items", status_code=201)
def add_item(household_id: str, data: schemas.ItemIn, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, household_id, parent=True)
    key = services.normalize(data.name)
    if not key:
        raise security.fail(400, "EMPTY_NAME", "Give the item a name.")

    item = {
        "_id": new_id(),
        "household_id": household_id,
        "name": data.name.strip(),
        "normalized_name": key,
        "is_permanent": data.is_permanent,
        "usual_price_fcfa": data.usual_price_fcfa,
        "active": True,
        "created_at": now(),
    }
    try:
        db.items.insert_one(item)
    except DuplicateKeyError:
        raise security.fail(409, "ITEM_EXISTS", "This item already exists.")

    if item["is_permanent"]:
        services.add_permanent_items(db, household_id)
    return {"id": item["_id"], "name": item["name"], "is_permanent": item["is_permanent"]}


@router.get("/{household_id}/list")
def shopping_list(household_id: str, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, household_id)
    rows = db.requests.find({"household_id": household_id, "active": True}).sort("created_at")
    entries = [services.entry(db, r) for r in rows]
    prices = [e["usual_price_fcfa"] for e in entries]
    return {
        "entries": entries,
        "estimated_total_fcfa": sum(p for p in prices if p is not None),
        "items_without_price": prices.count(None),
    }


@router.post("/{household_id}/trips/finish")
def finish_trip(household_id: str, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, household_id, parent=True)
    return {"permanent_items_added": services.add_permanent_items(db, household_id)}


@router.get("/{household_id}/purchases")
def purchases(household_id: str, limit: int = Query(50, ge=1, le=100), offset: int = Query(0, ge=0), user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, household_id)
    rows = list(db.purchases.find({"household_id": household_id}).sort("bought_at", -1).skip(offset).limit(limit))
    ids = [p["item_id"] for p in rows]
    names = {i["_id"]: i["name"] for i in db.items.find({"_id": {"$in": ids}})}
    recorders = {u["_id"]: u["name"] for u in db.users.find({"_id": {"$in": [p["recorded_by"] for p in rows]}}, {"name": 1})}
    return [{
        "name": names.get(p["item_id"], "Unknown item"),
        "quantity": p["quantity"],
        "price_fcfa": p["price_fcfa"],
        "bought_at": p["bought_at"].isoformat(),
        "recorded_by": recorders.get(p["recorded_by"], "Former member"),
    } for p in rows]


@router.get("/{household_id}/report")
def report(household_id: str, user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    security.require_member(db, user, household_id)
    rows = db.purchases.aggregate([
        {"$match": {"household_id": household_id}},
        {"$group": {"_id": "$item_id", "times": {"$sum": 1}, "total": {"$sum": "$price_fcfa"}}},
        {"$lookup": {"from": "items", "localField": "_id", "foreignField": "_id", "as": "item"}},
        {"$sort": {"times": -1}},
    ])
    return [{"name": r["item"][0]["name"] if r["item"] else "Unknown item", "times_bought": r["times"], "total_fcfa": r["total"]} for r in rows]


@router.patch("/items/{item_id}", status_code=501)
def update_item_placeholder(item_id: str):
    """PLACEHOLDER: implement parent-only item updates and normalized-name duplicate checks."""
    raise security.fail(
        501,
        "NOT_IMPLEMENTED",
        "Item editing is not implemented. Verify parent membership and normalized-name uniqueness.",
    )


@router.delete("/items/{item_id}", status_code=501)
def deactivate_item_placeholder(item_id: str):
    """PLACEHOLDER: deactivate an item while preserving purchase and request history."""
    raise security.fail(
        501,
        "NOT_IMPLEMENTED",
        "Item deactivation is not implemented. Preserve history and deactivate only for a parent.",
    )