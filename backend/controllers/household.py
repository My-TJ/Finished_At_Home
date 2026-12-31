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