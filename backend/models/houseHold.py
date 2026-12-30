from datetime import datetime, timezone
from bson import ObjectId
import secrets
import string


def generate_house_hold_code():
    characters = string.ascii_uppercase + string.digits

    return "".join(
        secrets.choice(characters) for _ in range(6)
    )


def create_house_hold_document(
    name: str,
    created_by: ObjectId,
):
    now = datetime.now(timezone.utc)

    return {
        "_id": ObjectId(),
        "name": name.strip(),
        "code": generate_house_hold_code(),
        "created_by": created_by,
        "created_at": now,
        "updated_at": now,
    }


def serialize_house_hold(house_hold: dict):
    return {
        "id": str(house_hold["_id"]),
        "name": house_hold["name"],
        "code": house_hold["code"],
        "created_by": str(house_hold["created_by"]),
        "created_at": house_hold["created_at"],
        "updated_at": house_hold["updated_at"],
    }