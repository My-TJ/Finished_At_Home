from datetime import datetime, timezone

from bson import ObjectId


def create_house_hold_member_document(
    household_id: ObjectId,
    user_id: ObjectId,
):
    return {
        "_id": ObjectId(),
        "household_id": household_id,
        "user_id": user_id,
        "role": "child",
        "joined_at": datetime.now(timezone.utc),
    }


def serialize_house_hold_member(member: dict):
    return {
        "id": str(member["_id"]),
        "household_id": str(member["household_id"]),
        "user_id": str(member["user_id"]),
        "role": member["role"],
        "joined_at": member["joined_at"],
    }