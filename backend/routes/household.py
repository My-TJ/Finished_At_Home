from fastapi import APIRouter, status

from controllers.household import create_house_hold
from controllers.household import delete_house_hold
from schemas.houseHold import HouseHoldCreate


router = APIRouter(
    prefix="/households",
    tags=["Households"],
)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_house_hold_route(data: HouseHoldCreate):
    # TODO: AUTHENTICATION
    # Replace this temporary ID with the ID from the authenticated user.
    user_id = "65f123456789abcdef123456"

    return await create_house_hold(
        data=data,
        user_id=user_id,
    )

@router.delete("/{household_id}/delete", status_code=status.HTTP_200_OK)
async def delete_house_hold_route(household_id: str):
    # TODO: AUTHENTICATION
    # TODO: Check that the authenticated user is a parent of this household.

    return await delete_house_hold(
        household_id=household_id
    )