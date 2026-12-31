from bson import ObjectId
from fastapi import HTTPException, status
from pymongo.errors import DuplicateKeyError

from database.connection import get_database
from models.house_hold_member import (
    create_house_hold_member_document,
    serialize_house_hold_member,
)
from schemas.house_hold_member import HouseHoldJoin
from models.house_hold_member import (
    serialize_house_hold_member,
    serialize_member_household,
)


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




async def get_house_hold_members(household_id: str):
    db = get_database()

    # Validate household ID
    if not ObjectId.is_valid(household_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid household ID.",
        )

    household_object_id = ObjectId(household_id)

    # Get household
    household = await db.households.find_one({
        "_id": household_object_id
    })

    if not household:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Household not found.",
        )

    # Get all memberships belonging to this household
    memberships = await db.houseHoldMembers.find({
        "household_id": household_object_id
    }).to_list(length=None)

    if not memberships:
        return {
            "success": True,
            "message": "No members found in this household.",
            "household": serialize_member_household(household),
            "members": [],
        }

    # Collect all user IDs
    user_ids = [
        member["user_id"]
        for member in memberships
    ]

    # Retrieve all users in one database query
    users = await db.users.find({
        "_id": {"$in": user_ids}
    }).to_list(length=None)

    # Create a lookup dictionary for users
    users_by_id = {
        user["_id"]: user
        for user in users
    }

    # Populate each membership
    populated_members = []

    for member in memberships:
        user = users_by_id.get(member["user_id"])

        populated_members.append(
            serialize_house_hold_member(
                member=member,
                user=user,
                household=household,
            )
        )

    return {
        "success": True,
        "message": "Household members retrieved successfully.",
        "household": serialize_member_household(household),
        "members": populated_members,
    }