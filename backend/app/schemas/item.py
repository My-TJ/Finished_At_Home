from pydantic import BaseModel, Field


class ItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    is_permanent: bool = False
    usual_price_fcfa: int | None = Field(default=None, ge=0)
