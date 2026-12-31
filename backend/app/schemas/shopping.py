from typing import Literal

from pydantic import BaseModel, Field

Status = Literal["almost_finished", "finished"]


class ReportIn(BaseModel):
    household_id: str
    item_id: str
    status: Status


class BuyIn(BaseModel):
    status: Literal["bought"]
    price_fcfa: int = Field(ge=0)
    quantity: int = Field(default=1, gt=0)
