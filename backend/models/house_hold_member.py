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

def serialize_member_user(user: dict):
    return {
        "id": str(user["_id"]),
        "full_name": user.get("full_name"),
        "email": user.get("email"),
        "avatar": user.get("avatar"),
        "is_verified": user.get("is_verified", False),
        "is_active": user.get("is_active", True),
    }

def serialize_member_household(household: dict):
    return {
        "id": str(household["_id"]),
        "name": household["name"],
        "code": household["code"],
    }