from typing import Literal
from pydantic import BaseModel, EmailStr, Field

Status = Literal["almost_finished", "finished"]

class RegisterIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class RefreshIn(BaseModel):
    refresh_token: str

class HouseholdIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)

class JoinIn(BaseModel):
    code: str = Field(min_length=6, max_length=20)

class RoleIn(BaseModel):
    role: Literal["parent", "child"]

class ItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    is_permanent: bool = False
    usual_price_fcfa: int | None = Field(default=None, ge=0)

class ReportIn(BaseModel):
    household_id: str
    item_id: str
    status: Status

class BuyIn(BaseModel):
    status: Literal["bought"]
    price_fcfa: int = Field(ge=0)
    quantity: int = Field(default=1, gt=0)