
from decimal import Decimal
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


PaymentMethod = Literal["cash", "cheque", "credit"]


class OrderItemInput(BaseModel):
    sku: str = Field(min_length=1, max_length=80)
    quantity: Decimal = Field(gt=0, max_digits=12, decimal_places=3)
    unit: str = Field(min_length=1, max_length=30)

    @field_validator("sku", "unit")
    @classmethod
    def normalize_text(cls, value: str) -> str:
        return value.strip()


class OrderValidationRequest(BaseModel):
    customer_code: str = Field(min_length=1, max_length=50)
    items: list[OrderItemInput] = Field(min_length=1)
    payment_method: PaymentMethod | None = None
    notes: str | None = None

    @field_validator("customer_code")
    @classmethod
    def normalize_customer_code(cls, value: str) -> str:
        return value.strip()

    @field_validator("notes")
    @classmethod
    def normalize_notes(cls, value: str | None) -> str | None:
        return value.strip() if value else value


class ValidationIssue(BaseModel):
    code: str
    field: str
    message: str


class ValidatedOrderItem(BaseModel):
    product_id: UUID
    sku: str
    product_name: str
    quantity: Decimal
    unit: str
    unit_price: Decimal
    line_total: Decimal


class OrderValidationResult(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    status: Literal["valid", "invalid", "needs_review"]
    can_create_order: bool
    requires_human_approval: bool

    customer_id: UUID | None = None
    customer_name: str | None = None

    items: list[ValidatedOrderItem] = Field(default_factory=list)
    total_amount: Decimal | None = None

    issues: list[ValidationIssue] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
