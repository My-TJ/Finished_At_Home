from pydantic import BaseModel, Field, field_validator


class HouseHoldCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str):
        value = value.strip()

        if len(value) < 2:
            raise ValueError("Household name must contain at least 2 characters")

        return value