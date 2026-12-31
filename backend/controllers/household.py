from bson import ObjectId
from pymongo.errors import DuplicateKeyError
from fastapi import HTTPException, status

from database.connection import get_database
from models.houseHold import (
    create_house_hold_document,
    serialize_house_hold,
)
from schemas.houseHold import HouseHoldCreate


async def create_house_hold(data: HouseHoldCreate, user_id: str):
    db = get_database()

    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID",
        )

    for _ in range(5):
        house_hold = create_house_hold_document(
            name=data.name,
            created_by=ObjectId(user_id),
        )

        try:
            result = await db.households.insert_one(house_hold)

            house_hold["_id"] = result.inserted_id

            return serialize_house_hold(house_hold)

        except DuplicateKeyError:
            continue

    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Could not generate a unique household code. Please try again.",
    )

# DELETE HOUSE HOLD WITH ITS MEMBERS

async def delete_house_hold(household_id: str):
    db = get_database()

    # Validate household ID
    if not ObjectId.is_valid(household_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid household ID.",
        )

    household_object_id = ObjectId(household_id)

    # Check if household exists
    household = await db.households.find_one({
        "_id": household_object_id
    })

    if not household:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Household not found.",
        )

    # Delete all household members
    members_result = await db.houseHoldMembers.delete_many({
        "household_id": household_object_id
    })

    # Delete the household
    household_result = await db.households.delete_one({
        "_id": household_object_id
    })

    if household_result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not delete the household.",
        )

    return {
        "success": True,
        "message": "Household and its members deleted successfully.",
        "deleted": {
            "household": household_result.deleted_count,
            "members": members_result.deleted_count,
        },
    }