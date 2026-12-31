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