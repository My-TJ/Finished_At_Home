from fastapi import APIRouter, status

from controllers.household import create_house_hold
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