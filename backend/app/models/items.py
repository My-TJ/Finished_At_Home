from fastapi import APIRouter, Depends, status
from pymongo.database import Database

from .. import schemas
from ..core import security
from ..database.connection import get_db
from ..controllers.item import create_item


router = APIRouter(
    prefix="/households/{household_id}/items",
    tags=["items"],
)


@router.post("", status_code=status.HTTP_201_CREATED)
def add_item(
    household_id: str,
    data: schemas.ItemIn,
    user: dict = Depends(security.current_user),
    db: Database = Depends(get_db),
):
    return create_item(
        household_id=household_id,
        data=data,
        user=user,
        db=db,
    )