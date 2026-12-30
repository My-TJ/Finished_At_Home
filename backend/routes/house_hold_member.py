from fastapi import APIRouter, status

from controllers.house_hold_member import join_house_hold
from schemas.house_hold_member import HouseHoldJoin


router = APIRouter(
    prefix="/households",
    tags=["Households"],
)


@router.post("/join", status_code=status.HTTP_200_OK)
async def join_house_hold_route(data: HouseHoldJoin):

    # TODO: AUTHENTICATION
    # Replace this with the authenticated user's ID later.
    user_id = "65f123456789abcdef123456"

    return await join_house_hold(
        data=data,
        user_id=user_id,
    )