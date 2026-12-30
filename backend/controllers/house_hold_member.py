from bson import ObjectId
from fastapi import HTTPException, status
from pymongo.errors import DuplicateKeyError

from database.connection import get_database
from models.house_hold_member import (
    create_house_hold_member_document,
    serialize_house_hold_member,
)
from schemas.house_hold_member import HouseHoldJoin


async def join_house_hold(
    data: HouseHoldJoin,
    user_id: str,
):
    db = get_database()

    # TODO: AUTHENTICATION
    # Replace the temporary user_id with the authenticated user's ID.

    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID",
        )

    household = await db.households.find_one({
        "code": data.code
    })

    if not household:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Household not found. Please check the code.",
        )

    existing_member = await db.houseHoldMembers.find_one({
        "household_id": household["_id"],
        "user_id": ObjectId(user_id),
    })

    if existing_member:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="You are already a member of this household.",
        )

    member = create_house_hold_member_document(
        household_id=household["_id"],
        user_id=ObjectId(user_id),
    )

    try:
        result = await db.houseHoldMembers.insert_one(member)
        member["_id"] = result.inserted_id

    except DuplicateKeyError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="You are already a member of this household.",
        )

    return {
        "message": "You have successfully joined the household.",
        "success": True,
        "household": {
            "id": str(household["_id"]),
            "name": household["name"],
            "code": household["code"],
        },
        "membership": serialize_house_hold_member(member),
    }