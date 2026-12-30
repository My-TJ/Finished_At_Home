from typing import Literal

from pydantic import BaseModel, Field


class HouseholdIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)


class JoinIn(BaseModel):
    code: str = Field(min_length=6, max_length=20)


class RoleIn(BaseModel):
    role: Literal["parent", "child"]
