from fastapi import APIRouter, Depends
from pymongo.database import Database
from pymongo.errors import DuplicateKeyError

from .. import schemas, services
from ..core import security
from ..database.connection import get_db, new_id, now

router = APIRouter(tags=["items"])


@router.get("/households/{household_id}/items")
def items(
    household_id: str,
    user: dict = Depends(security.current_user),
    db: Database = Depends(get_db),
):
    security.require_member(db, user, household_id)

    rows = list(
        db.items.find({
            "household_id": household_id,
            "active": {"$ne": False},
        }).sort("name", 1)
    )

    # Get all creator IDs.
    creator_ids = list({
        item["createdBy"]
        for item in rows
        if item.get("createdBy")
    })

    # Fetch creators.
    users = {
        u["_id"]: u
        for u in db.users.find(
            {"_id": {"$in": creator_ids}}
        )
    }

    # Fetch household.
    household = db.households.find_one({"_id": household_id})

    result = []

    for item in rows:
        creator = users.get(item.get("createdBy"))

        result.append({
            "id": item["_id"],
            "name": item["name"],
            "is_permanent": item["is_permanent"],
            "usual_price_fcfa": item.get("usual_price_fcfa"),

            "createdBy": {
                "id": creator["_id"],
                "name": creator.get("name", "Unknown user"),
            } if creator else None,

            "household": {
                "id": household["_id"],
                "name": household["name"],
            } if household else None,
        })

    return result


@router.post("/households/{household_id}/items", status_code=201)
def add_item(
    household_id: str,
    data: schemas.ItemIn,
    user: dict = Depends(security.current_user),
    db: Database = Depends(get_db),
):
    security.require_member(db, user, household_id, parent=True)
    key = services.normalize(data.name)
    if not key:
        raise security.fail(400, "EMPTY_NAME", "Give the item a name.")

    item = {
        "_id": new_id(),
        "household_id": household_id,
        "createdBy": user["_id"],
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
