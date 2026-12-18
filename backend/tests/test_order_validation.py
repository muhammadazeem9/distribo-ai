
from decimal import Decimal
from uuid import uuid4

import pytest
from sqlalchemy import select

from app.db.session import SessionLocal
from app.modules.tenants.models import Tenant
from app.modules.orders.schemas import OrderValidationRequest
from app.modules.orders.service import validate_order_request


@pytest.fixture
def demo_database():
    """Read-only access to the seeded demo distributor."""

    with SessionLocal() as db:
        tenant = db.scalar(
            select(Tenant).where(
                Tenant.slug == "demo-beverage-distribution"
            )
        )

        assert tenant is not None, (
            "Demo tenant not found. Run the demo seed script first."
        )

        yield db, tenant.id


def test_valid_order_calculates_correct_total(demo_database):
    db, tenant_id = demo_database

    request = OrderValidationRequest(
        customer_code="CUS-001",
        items=[
            {
                "sku": "BEV-001",
                "quantity": Decimal("5"),
                "unit": "carton",
            }
        ],
        payment_method="cash",
    )

    result = validate_order_request(db, tenant_id, request)

    assert result.status == "valid"
    assert result.can_create_order is True
    assert result.requires_human_approval is False

    assert result.customer_name == "Al Madina General Store"
    assert result.total_amount == Decimal("10500.00")

    assert len(result.items) == 1
    assert result.items[0].product_name == "Pepsi 1.5L"
    assert result.items[0].line_total == Decimal("10500.00")


def test_unknown_customer_is_rejected(demo_database):
    db, tenant_id = demo_database

    request = OrderValidationRequest(
        customer_code="UNKNOWN-999",
        items=[
            {
                "sku": "BEV-001",
                "quantity": Decimal("2"),
                "unit": "carton",
            }
        ],
    )

    result = validate_order_request(db, tenant_id, request)

    assert result.status == "invalid"
    assert result.can_create_order is False
    assert "CUSTOMER_NOT_FOUND" in [
        issue.code for issue in result.issues
    ]


def test_unknown_product_is_rejected(demo_database):
    db, tenant_id = demo_database

    request = OrderValidationRequest(
        customer_code="CUS-001",
        items=[
            {
                "sku": "UNKNOWN-SKU",
                "quantity": Decimal("2"),
                "unit": "carton",
            }
        ],
    )

    result = validate_order_request(db, tenant_id, request)

    assert result.status == "invalid"
    assert result.can_create_order is False
    assert "PRODUCT_NOT_FOUND" in [
        issue.code for issue in result.issues
    ]


def test_wrong_product_unit_is_rejected(demo_database):
    db, tenant_id = demo_database

    request = OrderValidationRequest(
        customer_code="CUS-001",
        items=[
            {
                "sku": "BEV-001",
                "quantity": Decimal("2"),
                "unit": "piece",
            }
        ],
    )

    result = validate_order_request(db, tenant_id, request)

    assert result.status == "invalid"
    assert "UNIT_MISMATCH" in [
        issue.code for issue in result.issues
    ]


def test_credit_order_requires_human_approval(demo_database):
    db, tenant_id = demo_database

    request = OrderValidationRequest(
        customer_code="CUS-001",
        items=[
            {
                "sku": "BEV-001",
                "quantity": Decimal("2"),
                "unit": "carton",
            }
        ],
        payment_method="credit",
    )

    result = validate_order_request(db, tenant_id, request)

    assert result.status == "needs_review"
    assert result.can_create_order is False
    assert result.requires_human_approval is True
    assert result.total_amount == Decimal("4200.00")


def test_cross_tenant_records_are_not_accessible(demo_database):
    db, _ = demo_database

    another_tenant_id = uuid4()

    request = OrderValidationRequest(
        customer_code="CUS-001",
        items=[
            {
                "sku": "BEV-001",
                "quantity": Decimal("2"),
                "unit": "carton",
            }
        ],
    )

    result = validate_order_request(
        db,
        another_tenant_id,
        request,
    )

    assert result.status == "invalid"
    assert result.can_create_order is False

    issue_codes = [issue.code for issue in result.issues]

    assert "CUSTOMER_NOT_FOUND" in issue_codes
    assert "PRODUCT_NOT_FOUND" in issue_codes


def test_zero_quantity_is_rejected_by_schema():
    with pytest.raises(ValueError):
        OrderValidationRequest(
            customer_code="CUS-001",
            items=[
                {
                    "sku": "BEV-001",
                    "quantity": Decimal("0"),
                    "unit": "carton",
                }
            ],
        )
