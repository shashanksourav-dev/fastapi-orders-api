import uuid
from datetime import datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

OrderStatus = Literal[
    "pending", "confirmed", "processing", "shipped", "delivered", "cancelled", "refunded"
]


class OrderCreate(BaseModel):
    order_number: str = Field(..., min_length=3, max_length=50)
    customer_name: str = Field(..., min_length=1, max_length=200)
    customer_email: EmailStr
    status: OrderStatus = "pending"
    total_amount: Decimal = Field(..., gt=0)
    quantity: int = Field(1, ge=1)
    metadata: dict[str, Any] = Field(default_factory=dict)
    tags: list[str] = Field(default_factory=list)


class OrderUpdate(BaseModel):
    customer_name: str | None = Field(default=None, min_length=1, max_length=200)
    customer_email: EmailStr | None = None
    status: OrderStatus | None = None
    total_amount: Decimal | None = Field(default=None, gt=0)
    quantity: int | None = Field(default=None, ge=1)
    metadata: dict[str, Any] | None = None
    tags: list[str] | None = None


class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    order_id: uuid.UUID
    order_number: str
    customer_name: str
    customer_email: EmailStr
    status: OrderStatus
    total_amount: Decimal
    quantity: int
    metadata: dict[str, Any] = Field(validation_alias="order_metadata")
    tags: list[str]
    created_at: datetime
    updated_at: datetime