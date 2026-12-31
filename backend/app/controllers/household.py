from bson import ObjectId
from pymongo.errors import DuplicateKeyError
from fastapi import HTTPException, status
from pymongo.database import Database

from ..core import security

from ..database.connection import get_db
from ..models.household import (
    create_house_hold_document,
    serialize_house_hold,
)
from ..schemas.household import HouseholdIn


async def create(data: HouseholdIn, user_id: str):
    db = get_db()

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

def delete_household(
    household_id: str,
    user: dict,
    db: Database,
):
    # Verify that the user is a parent of this household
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


def remove_household_member(
    household_id: str,
    member_id: str,
    user: dict,
    db: Database,
):
    # Confirm that the current user is a parent of this household.
    current_member = security.require_member(
        db,
        user,
        household_id,
        parent=True,
    )

    # Find the member we want to remove.
    target_member = db.members.find_one({
        "_id": member_id,
        "household_id": household_id,
    })

    if target_member is None:
        raise security.fail(
            404,
            "MEMBER_NOT_FOUND",
            "This member was not found in the household.",
        )

    # Prevent a parent from removing themselves.
    if current_member["_id"] == member_id:
        raise security.fail(
            409,
            "OWN_MEMBERSHIP",
            "You cannot remove yourself. Ask another parent to remove you.",
        )

    # Make sure the household always has at least one parent.
    if target_member["role"] == "parent":
        parent_count = db.members.count_documents({
            "household_id": household_id,
            "role": "parent",
        })

        if parent_count <= 1:
            raise security.fail(
                409,
                "FINAL_PARENT",
                "You cannot remove the last parent from this household.",
            )

    # Remove only the membership record.
    result = db.members.delete_one({
        "_id": member_id,
        "household_id": household_id,
    })

    if result.deleted_count == 0:
        raise security.fail(
            404,
            "MEMBER_NOT_FOUND",
            "This member could not be removed.",
        )

    return {
        "success": True,
        "message": "Member removed from the household successfully.",
        "member_id": member_id,
    }