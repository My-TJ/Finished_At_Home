from pymongo.database import Database
from pymongo.errors import DuplicateKeyError

from ..core import security
from ..database.connection import new_id, now
from ..services import item as services


def create_item(
    household_id: str,
    data,
    user: dict,
    db: Database,
):
    security.require_member(
        db,
        user,
        household_id,
        parent=True,
    )

    key = services.normalize(data.name)

    if not key:
        raise security.fail(
            400,
            "EMPTY_NAME",
            "Give the item a name.",
        )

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
        raise security.fail(
            409,
            "ITEM_EXISTS",
            "This item already exists.",
        )

    if item["is_permanent"]:
        services.add_permanent_items(db, household_id)

    return {
        "id": item["_id"],
        "household_id": item["household_id"],
        "createdBy": item["createdBy"],
        "name": item["name"],
        "is_permanent": item["is_permanent"],
    }

def update_item(
    item_id: str,
    data,
    user: dict,
    db: Database,
):
    # Find the item.
    item = db.items.find_one({
        "_id": item_id,
        "active": {"$ne": False},
    })

    if item is None:
        raise security.fail(
            404,
            "ITEM_NOT_FOUND",
            "Item not found.",
        )

    household_id = item["household_id"]

    # Only parents can update household items.
    security.require_member(
        db,
        user,
        household_id,
        parent=True,
    )

    # Normalize the new item name.
    key = services.normalize(data.name)

    if not key:
        raise security.fail(
            400,
            "EMPTY_NAME",
            "Give the item a name.",
        )

    update_data = {
        "name": data.name.strip(),
        "normalized_name": key,
        "is_permanent": data.is_permanent,
        "usual_price_fcfa": data.usual_price_fcfa,
        "updated_at": now(),
    }

    try:
        result = db.items.update_one(
            {"_id": item_id, "household_id": household_id},
            {"$set": update_data},
        )

    except DuplicateKeyError:
        raise security.fail(
            409,
            "ITEM_EXISTS",
            "An item with this name already exists in this household.",
        )

    if result.matched_count == 0:
        raise security.fail(
            404,
            "ITEM_NOT_FOUND",
            "Item not found.",
        )

    # Refresh permanent items in the shopping cycle when necessary.
    if data.is_permanent:
        services.add_permanent_items(db, household_id)

    return {
        "id": item_id,
        "household_id": household_id,
        "name": update_data["name"],
        "is_permanent": update_data["is_permanent"],
        "usual_price_fcfa": update_data["usual_price_fcfa"],
        "updated_at": update_data["updated_at"],
    }

def deactivate_item(item_id: str, user: dict, db: Database):
    # Find the active item
    item = db.items.find_one({
        "_id": item_id,
        "active": {"$ne": False},
    })

    if item is None:
        raise security.fail(
            404,
            "ITEM_NOT_FOUND",
            "Item not found or has already been deleted.",
        )

    household_id = item["household_id"]

    # Verify that the user is a parent of the household
    security.require_member(
        db,
        user,
        household_id,
        parent=True,
    )

    # Deactivate the item
    result = db.items.update_one(
        {
            "_id": item_id,
            "household_id": household_id,
            "active": {"$ne": False},
        },
        {
            "$set": {
                "active": False,
                "deleted_at": now(),
                "deleted_by": user["_id"],
            }
        },
    )

    if result.modified_count == 0:
        raise security.fail(
            409,
            "ITEM_ALREADY_DELETED",
            "This item has already been deleted.",
        )

    return {
        "success": True,
        "message": "Item deleted successfully.",
        "item_id": item_id,
    }