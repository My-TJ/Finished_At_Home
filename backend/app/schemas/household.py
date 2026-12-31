from typing import Literal

from pydantic import BaseModel, Field, field_validator


class HouseholdIn(BaseModel):
    name: str = Field(min_length=2, max_length=60)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str):
        value = value.strip()

        if len(value) < 2:
            raise ValueError("Household name must contain at least 2 characters")

        return value



class JoinIn(BaseModel):
    code: str = Field(min_length=6, max_length=20)


class RoleIn(BaseModel):
    role: Literal["parent", "child"]
