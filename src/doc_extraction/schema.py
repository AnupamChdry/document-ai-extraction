from pydantic import BaseModel, Field


class LineItem(BaseModel):
    name: str
    quantity: int | None = Field(default=None, ge=0)
    price: float | None = Field(default=None, ge=0)


class Receipt(BaseModel):
    items: list[LineItem] = Field(default_factory=list)
    subtotal: float | None = Field(default=None, ge=0)
    tax: float | None = Field(default=None, ge=0)
    service_charge: float | None = Field(default=None, ge=0)
    discount: float | None = Field(default=None, ge=0)
    total: float | None = Field(default=None, ge=0)
