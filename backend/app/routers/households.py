import time
from collections import defaultdict

from fastapi import APIRouter, Depends
from pymongo.database import Database

from .. import schemas
from ..core import security
from ..database.connection import client, get_db, new_id, now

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
    house = {
        "_id": new_id(),
        "name": data.name,
        "invite_code": code,
        "created_by": user["_id"],
        "created_at": now(),
    }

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

    house = db.households.find_one({"invite_code": data.code})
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
        {"$set": {"invite_code": security.hash_code(code), "updated_at": now()}},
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


@router.delete("/{household_id}/delete", status_code=200)
def delete_household(
    household_id: str,
    user: dict = Depends(security.current_user),
    db: Database = Depends(get_db),
):
    # Only a parent can delete the household
    security.require_member(
        db,
        user,
        household_id,
        parent=True,
    )

    # Delete all household memberships
    members_result = db.members.delete_many({
        "household_id": household_id
    })

    # Delete the household
    household_result = db.households.delete_one({
        "_id": household_id
    })

    if household_result.deleted_count == 0:
        raise security.fail(
            404,
            "HOUSEHOLD_NOT_FOUND",
            "Household not found.",
        )

    return {
        "success": True,
        "message": "Household deleted successfully.",
        "deleted": {
            "household": household_result.deleted_count,
            "members": members_result.deleted_count,
        },
    }
