import re

from pydantic import BaseModel, Field, field_validator


class HouseHoldJoin(BaseModel):
    code: str = Field(min_length=6, max_length=6)

    @field_validator("code")
    @classmethod
    def validate_code(cls, value: str):
        value = value.strip().upper()

        if not re.fullmatch(r"[A-Z0-9]{6}", value):
            raise ValueError(
                "Household code must contain exactly 6 letters or numbers"
            )

        return value